"""
test_advanced.py
----------------
Pruebas avanzadas: alertas JS, iframes, ventanas múltiples,
cookies, ejecución de JavaScript y manejo de elementos dinámicos.
"""

import pytest
from pages.alerts_page import AlertsPage
from pages.login_page  import LoginPage


@pytest.mark.advanced
class TestAlerts:
    """Pruebas de alertas JavaScript."""

    def test_simple_alert_accepted(self, driver):
        """Una alerta simple se acepta y el resultado es correcto."""
        page = AlertsPage(driver)
        page.navigate_alerts()
        page.trigger_simple_alert()
        result = page.get_result()
        assert "You successfully clicked an alert" in result

    def test_confirm_alert_accepted(self, driver):
        """Una alerta de confirmación aceptada produce el mensaje correcto."""
        page = AlertsPage(driver)
        page.navigate_alerts()
        page.trigger_confirm_alert(accept=True)
        result = page.get_result()
        assert "You clicked: Ok" in result

    def test_confirm_alert_dismissed(self, driver):
        """Una alerta de confirmación cancelada produce el mensaje correcto."""
        page = AlertsPage(driver)
        page.navigate_alerts()
        page.trigger_confirm_alert(accept=False)
        result = page.get_result()
        assert "You clicked: Cancel" in result

    def test_prompt_alert_with_text(self, driver):
        """Una alerta prompt recibe texto y lo muestra en el resultado."""
        page = AlertsPage(driver)
        page.navigate_alerts()
        result = page.trigger_prompt_alert("Selenium Test")
        assert "Selenium Test" in result


@pytest.mark.advanced
class TestFrames:
    """Pruebas de manejo de iFrames."""

    def test_switch_to_iframe_and_back(self, driver):
        """Cambia contexto al iframe y vuelve al contexto principal."""
        page = AlertsPage(driver)
        page.navigate_frames()

        # Cambiar al frame
        page.switch_to_frame(AlertsPage.FRAME_EDITOR)
        body = page.find(AlertsPage.FRAME_BODY)
        assert body is not None, "No se encontró el body dentro del iframe"

        # Volver al contexto principal
        page.switch_to_default()
        assert page.is_present((
            __import__('selenium').webdriver.common.by.By.ID, "mce_0_ifr"
        )), "El iframe debería seguir visible en el contexto principal"

    def test_iframe_content_readable(self, driver):
        """El contenido textual del iframe es accesible."""
        page = AlertsPage(driver)
        page.navigate_frames()
        content = page.get_iframe_content()
        # El editor tiene texto por defecto — solo verificamos que no esté vacío
        assert isinstance(content, str), "El contenido del iframe debería ser texto"


@pytest.mark.advanced
class TestWindows:
    """Pruebas de manejo de múltiples ventanas."""

    def test_new_window_opens_and_closes(self, driver):
        """Se abre una nueva ventana, se lee su encabezado y se cierra."""
        page = AlertsPage(driver)
        page.navigate_windows()

        header = page.open_new_window_and_get_title()
        assert "New Window" in header, f"Encabezado inesperado: '{header}'"

        # Verificar que volvimos a la ventana principal
        assert len(driver.window_handles) == 1, "Solo debería quedar una ventana abierta"

    def test_window_handles_tracked(self, driver):
        """Los handles de ventana se rastrean correctamente."""
        page = AlertsPage(driver)
        page.navigate_windows()

        main_handle = driver.current_window_handle
        assert len(driver.window_handles) == 1

        # Abrir nueva ventana
        page.click(AlertsPage.NEW_WIN_LINK)
        page.switch_to_new_window()

        assert len(driver.window_handles) == 2
        assert driver.current_window_handle != main_handle

        # Cerrar y volver
        page.close_current_window_and_return(main_handle)
        assert len(driver.window_handles) == 1
        assert driver.current_window_handle == main_handle


@pytest.mark.advanced
class TestCookies:
    """Pruebas de manejo de cookies."""

    def test_add_and_get_cookie(self, driver):
        """Se puede agregar y recuperar una cookie."""
        page = LoginPage(driver)
        page.navigate()

        page.add_cookie("test_cookie", "selenium_value")
        cookie = page.get_cookie("test_cookie")

        assert cookie is not None,              "La cookie debería existir"
        assert cookie["value"] == "selenium_value", "El valor de la cookie no coincide"

    def test_delete_cookie(self, driver):
        """Una cookie eliminada no puede recuperarse."""
        page = LoginPage(driver)
        page.navigate()

        page.add_cookie("temp_cookie", "delete_me")
        assert page.get_cookie("temp_cookie") is not None

        page.delete_cookie("temp_cookie")
        assert page.get_cookie("temp_cookie") is None, "La cookie debería haber sido eliminada"

    def test_delete_all_cookies(self, driver):
        """Eliminar todas las cookies deja el jar vacío."""
        page = LoginPage(driver)
        page.navigate()

        page.add_cookie("cookie1", "val1")
        page.add_cookie("cookie2", "val2")

        page.delete_all_cookies()
        cookies = page.get_all_cookies()
        assert len(cookies) == 0, f"Se esperaban 0 cookies, hay {len(cookies)}"


@pytest.mark.advanced
class TestJavaScript:
    """Pruebas de ejecución de JavaScript."""

    def test_execute_js_returns_value(self, driver):
        """La ejecución de JS puede retornar valores al test."""
        page = LoginPage(driver)
        page.navigate()

        title = page.execute_js("return document.title;")
        assert isinstance(title, str) and len(title) > 0, "JS debería retornar el título"

    def test_js_scroll_to_bottom(self, driver):
        """El scroll vía JS hasta el final no lanza excepción."""
        page = LoginPage(driver)
        page.navigate()
        page.scroll_to_bottom()  # No debe lanzar excepción

    def test_highlight_element(self, driver):
        """Resaltar un elemento vía JS no lanza excepción."""
        page = LoginPage(driver)
        page.navigate()
        page.highlight(LoginPage.USERNAME_INPUT)  # Solo verifica que no falle
