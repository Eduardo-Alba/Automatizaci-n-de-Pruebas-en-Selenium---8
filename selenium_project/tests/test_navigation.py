"""
test_navigation.py
------------------
Pruebas de navegación general y elementos dinámicos.
Sitio de práctica: https://the-internet.herokuapp.com/
"""

import pytest
from pages.home_page    import HomePage
from pages.dynamic_page import DynamicPage


@pytest.mark.smoke
class TestNavigation:
    """Pruebas básicas de navegación."""

    def test_home_page_loads(self, driver):
        """La página principal carga correctamente."""
        page = HomePage(driver)
        page.navigate()
        assert page.is_page_loaded(), "La página principal no cargó"

    def test_home_page_title(self, driver):
        """El título de la página contiene 'The Internet'."""
        page = HomePage(driver)
        page.navigate()
        assert "The Internet" in page.title

    def test_home_page_has_links(self, driver):
        """La página principal tiene múltiples enlaces de práctica."""
        page = HomePage(driver)
        page.navigate()
        links = page.get_all_menu_links()
        assert len(links) > 10, f"Se esperaban más de 10 links, se encontraron {len(links)}"

    def test_navigate_back_and_forward(self, driver):
        """La navegación hacia atrás y adelante funciona correctamente."""
        page = HomePage(driver)
        page.navigate()
        initial_url = page.current_url

        page.click_link("Login Page")
        assert initial_url != page.current_url, "La URL debería haber cambiado"

        page.go_back()
        assert page.current_url == initial_url, "Debería haber regresado a la página inicial"

        page.go_forward()
        assert "login" in page.current_url.lower()

    def test_page_refresh(self, driver):
        """La página se recarga sin errores."""
        page = HomePage(driver)
        page.navigate()
        page.refresh()
        assert page.is_page_loaded()


@pytest.mark.regression
class TestDynamicElements:
    """Pruebas de esperas y elementos dinámicos."""

    def test_dynamic_loading_shows_result(self, driver):
        """El elemento oculto aparece después de hacer clic en Start."""
        page = DynamicPage(driver)
        page.navigate()
        result = page.load_and_get_result()
        assert "Hello World!" in result, f"Resultado inesperado: '{result}'"

    def test_loading_spinner_disappears(self, driver):
        """El spinner de carga desaparece antes de mostrar el resultado."""
        from utils.wait_helper import WaitHelper
        from selenium.webdriver.common.by import By

        page = DynamicPage(driver)
        page.navigate()
        page.click_start()

        # El spinner debe desaparecer
        WaitHelper.for_element_invisible(
            driver, (By.ID, "loading"), timeout=15
        )

        # El texto final debe ser visible
        assert page.is_visible(DynamicPage.FINISH_TEXT), "El texto final no apareció"

    def test_scroll_to_element(self, driver):
        """El scroll hasta un elemento funciona correctamente."""
        page = HomePage(driver)
        page.navigate()
        links = page.find_all(HomePage.MENU_LINKS)
        last_link = links[-1]

        # Scroll al último elemento
        driver.execute_script("arguments[0].scrollIntoView(true);", last_link)
        assert last_link.is_displayed(), "El último link debería ser visible tras el scroll"
