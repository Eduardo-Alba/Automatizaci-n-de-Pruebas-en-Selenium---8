"""
home_page.py
------------
Page Object para la página principal de práctica:
https://the-internet.herokuapp.com/
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):

    URL = "https://the-internet.herokuapp.com/"

    # ── Localizadores ────────────────────────────────────────────────────────
    PAGE_HEADER   = (By.CSS_SELECTOR, "h1.heading")
    MENU_LINKS    = (By.CSS_SELECTOR, "ul li a")
    LINK_BY_TEXT  = lambda self, text: (By.LINK_TEXT, text)

    # ── Acciones ─────────────────────────────────────────────────────────────

    def navigate(self):
        super().navigate(self.URL)

    def get_header(self) -> str:
        return self.get_text(self.PAGE_HEADER)

    def get_all_menu_links(self) -> list:
        elements = self.find_all(self.MENU_LINKS)
        return [el.text for el in elements]

    def click_link(self, link_text: str):
        self.click((By.LINK_TEXT, link_text))

    def is_page_loaded(self) -> bool:
        return self.is_visible(self.PAGE_HEADER)
