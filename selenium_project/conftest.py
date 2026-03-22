"""
conftest.py
-----------
Configuración central de pytest:
 - Fixtures de WebDriver (single y multi-browser)
 - Captura automática de screenshots en fallos
 - Opción --browser por línea de comandos
"""

import os
import pytest
from utils.driver_factory import DriverFactory

# ── Opción CLI: --browser ────────────────────────────────────────────────────

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Navegador a usar: chrome | firefox | edge  (default: chrome)"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Ejecutar en modo headless (sin interfaz gráfica)"
    )

# ── Fixture principal (un navegador por sesión de test) ─────────────────────

@pytest.fixture(scope="function")
def driver(request):
    """
    Fixture estándar. Un WebDriver por función de test.
    Se configura con --browser y --headless desde la CLI.
    """
    browser  = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    drv = DriverFactory.get_driver(browser, headless=headless)
    drv.maximize_window()

    yield drv

    drv.quit()


# ── Fixture multi-browser (parametrizado automáticamente) ───────────────────

@pytest.fixture(params=["chrome", "firefox"], scope="function")
def multi_browser_driver(request):
    """
    Ejecuta el mismo test en Chrome y Firefox automáticamente.
    Uso: def test_algo(multi_browser_driver): ...
    """
    headless = request.config.getoption("--headless")
    drv = DriverFactory.get_driver(request.param, headless=headless)
    drv.maximize_window()
    yield drv
    drv.quit()


# ── Hook: captura screenshot en caso de fallo ────────────────────────────────

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Después de cada test, si falló, captura screenshot y lo adjunta al reporte.
    Compatible con pytest-html y Allure.
    """
    outcome = yield
    rep     = outcome.get_result()

    if rep.when == "call" and rep.failed:
        drv = item.funcargs.get("driver") or item.funcargs.get("multi_browser_driver")
        if drv:
            os.makedirs("screenshots", exist_ok=True)
            test_name = item.name.replace("/", "_").replace("::", "__")
            path = f"screenshots/FAIL_{test_name}.png"
            drv.save_screenshot(path)

            # Adjuntar a Allure si está disponible
            try:
                import allure
                with open(path, "rb") as f:
                    allure.attach(
                        f.read(),
                        name="screenshot_fallo",
                        attachment_type=allure.attachment_type.PNG
                    )
            except ImportError:
                pass  # Allure no instalado, el screenshot igual se guarda en disco

            # Adjuntar a pytest-html
            if hasattr(item, "extra"):
                from pytest_html import extras
                item.extra.append(extras.image(path))
