"""
base_page.py
------------
Clase base para todos los Page Objects del proyecto.
Centraliza la lógica común de interacción con el navegador.
"""

import os
import time
import logging
from selenium.webdriver.common.by           import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui          import WebDriverWait, Select
from selenium.webdriver.support             import expected_conditions as EC
from selenium.common.exceptions             import (
    TimeoutException,
    StaleElementReferenceException,
    NoSuchElementException,
)
from utils.wait_helper import WaitHelper

logger = logging.getLogger(__name__)

DEFAULT_TIMEOUT = 10


class BasePage:
    """
    Proporciona métodos reutilizables de Selenium.
    Toda página concreta debe heredar de esta clase.

    Uso:
        class LoginPage(BasePage):
            URL = 'https://...'
    """

    def __init__(self, driver):
        self.driver  = driver
        self.wait    = WebDriverWait(driver, DEFAULT_TIMEOUT)
        self.actions = ActionChains(driver)

    # ── Navegación ───────────────────────────────────────────────────────────

    def navigate(self, url: str):
        """Abre la URL indicada en el navegador."""
        logger.info("Navegando a: %s", url)
        self.driver.get(url)

    def refresh(self):
        self.driver.refresh()

    def go_back(self):
        self.driver.back()

    def go_forward(self):
        self.driver.forward()

    @property
    def title(self) -> str:
        return self.driver.title

    @property
    def current_url(self) -> str:
        return self.driver.current_url

    # ── Búsqueda de Elementos ────────────────────────────────────────────────

    def find(self, locator: tuple, timeout: int = DEFAULT_TIMEOUT):
        """Busca y retorna un elemento visible. Lanza TimeoutException si no aparece."""
        return WaitHelper.for_element_visible(self.driver, locator, timeout)

    def find_all(self, locator: tuple, timeout: int = DEFAULT_TIMEOUT):
        """Retorna lista de todos los elementos que coinciden con el localizador."""
        return WaitHelper.for_all_elements(self.driver, locator, timeout)

    def find_clickable(self, locator: tuple, timeout: int = DEFAULT_TIMEOUT):
        """Retorna el elemento cuando esté listo para ser clicado."""
        return WaitHelper.for_element_clickable(self.driver, locator, timeout)

    def is_visible(self, locator: tuple, timeout: int = 5) -> bool:
        """Retorna True si el elemento es visible antes del timeout."""
        try:
            WaitHelper.for_element_visible(self.driver, locator, timeout)
            return True
        except TimeoutException:
            return False

    def is_present(self, locator: tuple, timeout: int = 5) -> bool:
        """Retorna True si el elemento existe en el DOM."""
        try:
            WaitHelper.for_element_present(self.driver, locator, timeout)
            return True
        except TimeoutException:
            return False

    # ── Acciones sobre Elementos ─────────────────────────────────────────────

    def click(self, locator: tuple, timeout: int = DEFAULT_TIMEOUT):
        """Espera a que el elemento sea clickeable y lo clica."""
        element = self.find_clickable(locator, timeout)
        logger.info("Click en: %s", locator)
        element.click()

    def js_click(self, locator: tuple):
        """Clic vía JavaScript (útil cuando el clic normal falla por overlays)."""
        element = self.find(locator)
        self.driver.execute_script("arguments[0].click();", element)

    def type_text(self, locator: tuple, text: str, clear: bool = True):
        """Escribe texto en un campo. Limpia primero si clear=True."""
        element = self.find(locator)
        if clear:
            element.clear()
        element.send_keys(text)
        logger.info("Texto ingresado en %s: '%s'", locator, text)

    def get_text(self, locator: tuple) -> str:
        """Retorna el texto visible del elemento."""
        return self.find(locator).text

    def get_attribute(self, locator: tuple, attribute: str) -> str:
        """Retorna el valor de un atributo del elemento."""
        return self.find(locator).get_attribute(attribute)

    def get_value(self, locator: tuple) -> str:
        """Retorna el valor del atributo 'value' (útil en inputs)."""
        return self.get_attribute(locator, "value")

    def hover(self, locator: tuple):
        """Mueve el mouse sobre el elemento sin hacer clic."""
        element = self.find(locator)
        self.actions.move_to_element(element).perform()

    def drag_and_drop(self, source_locator: tuple, target_locator: tuple):
        """Arrastra el elemento fuente al elemento destino."""
        source = self.find(source_locator)
        target = self.find(target_locator)
        self.actions.drag_and_drop(source, target).perform()

    def scroll_to(self, locator: tuple):
        """Hace scroll hasta que el elemento sea visible en pantalla."""
        element = self.find(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def scroll_to_bottom(self):
        """Hace scroll hasta el final de la página."""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    # ── Dropdowns (elemento <select>) ────────────────────────────────────────

    def select_by_text(self, locator: tuple, text: str):
        Select(self.find(locator)).select_by_visible_text(text)

    def select_by_value(self, locator: tuple, value: str):
        Select(self.find(locator)).select_by_value(value)

    def select_by_index(self, locator: tuple, index: int):
        Select(self.find(locator)).select_by_index(index)

    # ── JavaScript ───────────────────────────────────────────────────────────

    def execute_js(self, script: str, *args):
        """Ejecuta JavaScript arbitrario en el contexto de la página."""
        return self.driver.execute_script(script, *args)

    def set_value_js(self, locator: tuple, value: str):
        """Establece el valor de un input vía JavaScript (bypass de validaciones)."""
        element = self.find(locator)
        self.driver.execute_script(f"arguments[0].value='{value}';", element)

    def highlight(self, locator: tuple):
        """Resalta el elemento con borde rojo (útil para debugging)."""
        element = self.find(locator)
        self.driver.execute_script(
            "arguments[0].style.border='3px solid red';", element
        )

    # ── Ventanas y Frames ────────────────────────────────────────────────────

    def switch_to_new_window(self):
        """Cambia el contexto a la ventana/pestaña más reciente."""
        self.driver.switch_to.window(self.driver.window_handles[-1])

    def switch_to_window(self, handle: str):
        self.driver.switch_to.window(handle)

    def close_current_window_and_return(self, main_handle: str):
        """Cierra la ventana actual y vuelve al handle indicado."""
        self.driver.close()
        self.driver.switch_to.window(main_handle)

    def switch_to_frame(self, locator: tuple):
        """Cambia el contexto al iframe indicado por localizador."""
        WaitHelper.for_frame_and_switch(self.driver, locator)

    def switch_to_default(self):
        """Vuelve al contexto principal (fuera de cualquier frame)."""
        self.driver.switch_to.default_content()

    def switch_to_parent_frame(self):
        """Sube un nivel en la jerarquía de frames."""
        self.driver.switch_to.parent_frame()

    # ── Alertas JavaScript ───────────────────────────────────────────────────

    def accept_alert(self) -> str:
        """Acepta la alerta activa y retorna su texto."""
        alert = WaitHelper.for_alert(self.driver)
        text  = alert.text
        alert.accept()
        logger.info("Alerta aceptada. Texto: '%s'", text)
        return text

    def dismiss_alert(self) -> str:
        """Descarta la alerta activa y retorna su texto."""
        alert = WaitHelper.for_alert(self.driver)
        text  = alert.text
        alert.dismiss()
        return text

    def type_in_alert(self, text: str):
        """Escribe texto en una alerta tipo prompt."""
        alert = WaitHelper.for_alert(self.driver)
        alert.send_keys(text)
        alert.accept()

    # ── Cookies ──────────────────────────────────────────────────────────────

    def add_cookie(self, name: str, value: str, **kwargs):
        self.driver.add_cookie({"name": name, "value": value, **kwargs})

    def get_cookie(self, name: str) -> dict | None:
        return self.driver.get_cookie(name)

    def delete_cookie(self, name: str):
        self.driver.delete_cookie(name)

    def delete_all_cookies(self):
        self.driver.delete_all_cookies()

    def get_all_cookies(self) -> list:
        return self.driver.get_cookies()

    # ── Evidencias ───────────────────────────────────────────────────────────

    def take_screenshot(self, name: str = "screenshot") -> str:
        """Guarda una captura de pantalla en la carpeta screenshots/."""
        os.makedirs("screenshots", exist_ok=True)
        timestamp = int(time.time())
        path = f"screenshots/{name}_{timestamp}.png"
        self.driver.save_screenshot(path)
        logger.info("Screenshot guardado: %s", path)
        return path

    # ── Retry helper ─────────────────────────────────────────────────────────

    def retry_click(self, locator: tuple, retries: int = 3):
        """Reintenta el clic ante StaleElementReferenceException."""
        for attempt in range(1, retries + 1):
            try:
                self.find_clickable(locator).click()
                return
            except StaleElementReferenceException:
                logger.warning("StaleElement — intento %d/%d en %s", attempt, retries, locator)
        raise StaleElementReferenceException(
            f"No se pudo hacer clic en {locator} tras {retries} intentos"
        )
