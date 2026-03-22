"""
dynamic_page.py
---------------
Page Object para practicar elementos dinámicos:
https://the-internet.herokuapp.com/dynamic_loading/1
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.wait_helper import WaitHelper


class DynamicPage(BasePage):

    URL = "https://the-internet.herokuapp.com/dynamic_loading/1"

    # ── Localizadores ────────────────────────────────────────────────────────
    START_BTN    = (By.CSS_SELECTOR, "#start button")
    LOADING_SPIN = (By.ID, "loading")
    FINISH_TEXT  = (By.CSS_SELECTOR, "#finish h4")

    # ── Acciones ─────────────────────────────────────────────────────────────

    def navigate(self):
        super().navigate(self.URL)

    def click_start(self):
        self.click(self.START_BTN)

    def wait_for_result(self, timeout: int = 15) -> str:
        """Espera a que desaparezca el spinner y retorna el texto final."""
        WaitHelper.for_element_invisible(self.driver, self.LOADING_SPIN, timeout)
        return self.get_text(self.FINISH_TEXT)

    def load_and_get_result(self) -> str:
        """Flujo completo: clic en Start y esperar resultado."""
        self.click_start()
        return self.wait_for_result()
