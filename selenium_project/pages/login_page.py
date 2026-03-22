"""
login_page.py
-------------
Page Object para la página de login de práctica:
https://practicetestautomation.com/practice-test-login/
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):

    URL = "https://practicetestautomation.com/practice-test-login/"

    # ── Localizadores ────────────────────────────────────────────────────────
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BTN     = (By.ID, "submit")
    ERROR_MSG      = (By.ID, "error")
    SUCCESS_HEADER = (By.CSS_SELECTOR, ".post-title")
    LOGOUT_BTN     = (By.CSS_SELECTOR, "a.button[href*='logout']")

    # ── Acciones de Página ───────────────────────────────────────────────────

    def navigate(self):
        super().navigate(self.URL)

    def enter_username(self, username: str):
        self.type_text(self.USERNAME_INPUT, username)

    def enter_password(self, password: str):
        self.type_text(self.PASSWORD_INPUT, password)

    def click_submit(self):
        self.click(self.SUBMIT_BTN)

    def login(self, username: str, password: str):
        """Flujo completo de login en un solo método."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_submit()

    # ── Verificaciones ───────────────────────────────────────────────────────

    def is_logged_in(self) -> bool:
        """Retorna True si el encabezado de bienvenida está visible."""
        return self.is_visible(self.SUCCESS_HEADER)

    def get_success_message(self) -> str:
        return self.get_text(self.SUCCESS_HEADER)

    def get_error_message(self) -> str:
        """Retorna el texto del mensaje de error."""
        return self.get_text(self.ERROR_MSG)

    def is_error_displayed(self) -> bool:
        return self.is_visible(self.ERROR_MSG)

    def logout(self):
        """Hace clic en el botón de logout (cuando esté logueado)."""
        self.click(self.LOGOUT_BTN)
