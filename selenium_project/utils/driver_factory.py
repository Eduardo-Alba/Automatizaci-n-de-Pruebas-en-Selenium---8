"""
driver_factory.py
-----------------
Fábrica de WebDrivers. Soporta Chrome, Firefox y Edge
con opción headless para CI/CD.
"""

from selenium import webdriver
from selenium.webdriver.chrome.service  import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service    import Service as EdgeService
from webdriver_manager.chrome           import ChromeDriverManager
from webdriver_manager.firefox          import GeckoDriverManager
from webdriver_manager.microsoft        import EdgeChromiumDriverManager
import logging

logger = logging.getLogger(__name__)


class DriverFactory:
    """Crea y configura instancias de WebDriver para distintos navegadores."""

    SUPPORTED_BROWSERS = ("chrome", "firefox", "edge")

    @staticmethod
    def get_driver(browser: str = "chrome", headless: bool = False) -> webdriver.Remote:
        """
        Retorna un WebDriver listo para usar.

        Args:
            browser  : 'chrome' | 'firefox' | 'edge'  (insensible a mayúsculas)
            headless : True para ejecutar sin interfaz gráfica (ideal en CI)

        Returns:
            Instancia de WebDriver configurada.

        Raises:
            ValueError: Si el navegador no está soportado.
        """
        browser = browser.lower().strip()
        logger.info("Iniciando navegador: %s  (headless=%s)", browser, headless)

        if browser == "chrome":
            return DriverFactory._chrome(headless)
        elif browser == "firefox":
            return DriverFactory._firefox(headless)
        elif browser == "edge":
            return DriverFactory._edge(headless)
        else:
            raise ValueError(
                f"Navegador '{browser}' no soportado. "
                f"Opciones válidas: {DriverFactory.SUPPORTED_BROWSERS}"
            )

    # ── Navegadores individuales ─────────────────────────────────────────────

    @staticmethod
    def _chrome(headless: bool) -> webdriver.Chrome:
        options = webdriver.ChromeOptions()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        if headless:
            options.add_argument("--headless=new")
        service = ChromeService(ChromeDriverManager().install())
        return webdriver.Chrome(service=service, options=options)

    @staticmethod
    def _firefox(headless: bool) -> webdriver.Firefox:
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        service = FirefoxService(GeckoDriverManager().install())
        return webdriver.Firefox(service=service, options=options)

    @staticmethod
    def _edge(headless: bool) -> webdriver.Edge:
        options = webdriver.EdgeOptions()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        if headless:
            options.add_argument("--headless=new")
        service = EdgeService(EdgeChromiumDriverManager().install())
        return webdriver.Edge(service=service, options=options)
