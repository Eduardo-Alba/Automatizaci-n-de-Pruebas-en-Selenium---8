"""
alerts_page.py
--------------
Page Object para practicar alertas JS, ventanas y frames:
https://the-internet.herokuapp.com/
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class AlertsPage(BasePage):

    URL_ALERTS  = "https://the-internet.herokuapp.com/javascript_alerts"
    URL_FRAMES  = "https://the-internet.herokuapp.com/iframe"
    URL_WINDOWS = "https://the-internet.herokuapp.com/windows"

    # ── Localizadores — Alertas ──────────────────────────────────────────────
    BTN_ALERT   = (By.CSS_SELECTOR, "button[onclick='jsAlert()']")
    BTN_CONFIRM = (By.CSS_SELECTOR, "button[onclick='jsConfirm()']")
    BTN_PROMPT  = (By.CSS_SELECTOR, "button[onclick='jsPrompt()']")
    RESULT_TEXT = (By.ID, "result")

    # ── Localizadores — Frames ───────────────────────────────────────────────
    FRAME_EDITOR = (By.ID, "mce_0_ifr")
    FRAME_BODY   = (By.CSS_SELECTOR, "body#tinymce")

    # ── Localizadores — Ventanas ─────────────────────────────────────────────
    NEW_WIN_LINK = (By.CSS_SELECTOR, "a[href='/windows/new']")
    WIN_HEADER   = (By.CSS_SELECTOR, "h3")

    # ── Alertas ──────────────────────────────────────────────────────────────

    def navigate_alerts(self):
        super().navigate(self.URL_ALERTS)

    def trigger_simple_alert(self) -> str:
        self.click(self.BTN_ALERT)
        return self.accept_alert()

    def trigger_confirm_alert(self, accept: bool = True) -> str:
        self.click(self.BTN_CONFIRM)
        if accept:
            return self.accept_alert()
        return self.dismiss_alert()

    def trigger_prompt_alert(self, text: str) -> str:
        self.click(self.BTN_PROMPT)
        self.type_in_alert(text)
        return self.get_text(self.RESULT_TEXT)

    def get_result(self) -> str:
        return self.get_text(self.RESULT_TEXT)

    # ── Frames ───────────────────────────────────────────────────────────────

    def navigate_frames(self):
        super().navigate(self.URL_FRAMES)

    def get_iframe_content(self) -> str:
        """Cambia al iFrame del editor, obtiene texto y vuelve al contexto principal."""
        self.switch_to_frame(self.FRAME_EDITOR)
        text = self.get_text(self.FRAME_BODY)
        self.switch_to_default()
        return text

    # ── Ventanas ─────────────────────────────────────────────────────────────

    def navigate_windows(self):
        super().navigate(self.URL_WINDOWS)

    def open_new_window_and_get_title(self) -> str:
        """Abre nueva ventana, lee el título y cierra."""
        main = self.driver.current_window_handle
        self.click(self.NEW_WIN_LINK)
        self.switch_to_new_window()
        header = self.get_text(self.WIN_HEADER)
        self.close_current_window_and_return(main)
        return header
