"""
wait_helper.py
--------------
Centraliza todas las esperas explícitas de Selenium.
Nunca usar time.sleep() en producción; usar estos métodos.
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support    import expected_conditions as EC
from selenium.common.exceptions    import TimeoutException
import logging

logger = logging.getLogger(__name__)

DEFAULT_TIMEOUT  = 10   # segundos
POLLING_INTERVAL = 0.5  # segundos (espera fluente)


class WaitHelper:
    """Métodos estáticos de espera para usar en cualquier Page Object."""

    # ── Visibilidad / Presencia ──────────────────────────────────────────────

    @staticmethod
    def for_element_visible(driver, locator: tuple, timeout: int = DEFAULT_TIMEOUT):
        """Espera hasta que el elemento sea visible en pantalla."""
        try:
            return WebDriverWait(driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
        except TimeoutException:
            logger.error("Timeout esperando visibilidad de %s", locator)
            raise

    @staticmethod
    def for_element_present(driver, locator: tuple, timeout: int = DEFAULT_TIMEOUT):
        """Espera hasta que el elemento esté en el DOM (puede estar oculto)."""
        return WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    @staticmethod
    def for_all_elements(driver, locator: tuple, timeout: int = DEFAULT_TIMEOUT):
        """Espera y retorna lista de todos los elementos que coinciden."""
        return WebDriverWait(driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )

    # ── Interacción ──────────────────────────────────────────────────────────

    @staticmethod
    def for_element_clickable(driver, locator: tuple, timeout: int = DEFAULT_TIMEOUT):
        """Espera hasta que el elemento sea clickeable (visible + habilitado)."""
        return WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    @staticmethod
    def for_element_invisible(driver, locator: tuple, timeout: int = DEFAULT_TIMEOUT):
        """Espera hasta que el elemento desaparezca de la vista."""
        return WebDriverWait(driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    @staticmethod
    def for_staleness(driver, element, timeout: int = DEFAULT_TIMEOUT):
        """Espera hasta que el elemento ya no exista en el DOM (útil tras recargas)."""
        return WebDriverWait(driver, timeout).until(
            EC.staleness_of(element)
        )

    # ── Texto / Atributos ────────────────────────────────────────────────────

    @staticmethod
    def for_text_in_element(driver, locator: tuple, text: str, timeout: int = DEFAULT_TIMEOUT):
        """Espera hasta que el elemento contenga el texto indicado."""
        return WebDriverWait(driver, timeout).until(
            EC.text_to_be_present_in_element(locator, text)
        )

    @staticmethod
    def for_text_in_value(driver, locator: tuple, text: str, timeout: int = DEFAULT_TIMEOUT):
        """Espera hasta que el atributo 'value' del elemento contenga el texto."""
        return WebDriverWait(driver, timeout).until(
            EC.text_to_be_present_in_element_value(locator, text)
        )

    # ── URL / Título ─────────────────────────────────────────────────────────

    @staticmethod
    def for_url_contains(driver, fragment: str, timeout: int = DEFAULT_TIMEOUT):
        """Espera hasta que la URL actual contenga el fragmento dado."""
        return WebDriverWait(driver, timeout).until(
            EC.url_contains(fragment)
        )

    @staticmethod
    def for_title_contains(driver, text: str, timeout: int = DEFAULT_TIMEOUT):
        """Espera hasta que el título de la página contenga el texto."""
        return WebDriverWait(driver, timeout).until(
            EC.title_contains(text)
        )

    # ── Alertas / Frames ─────────────────────────────────────────────────────

    @staticmethod
    def for_alert(driver, timeout: int = DEFAULT_TIMEOUT):
        """Espera hasta que haya una alerta JavaScript activa."""
        return WebDriverWait(driver, timeout).until(
            EC.alert_is_present()
        )

    @staticmethod
    def for_frame_and_switch(driver, locator: tuple, timeout: int = DEFAULT_TIMEOUT):
        """Espera hasta que el frame esté disponible y cambia el contexto a él."""
        return WebDriverWait(driver, timeout).until(
            EC.frame_to_be_available_and_switch_to_it(locator)
        )

    # ── Espera Implícita (se configura una sola vez en el driver) ────────────

    @staticmethod
    def set_implicit_wait(driver, seconds: int = DEFAULT_TIMEOUT):
        """
        Configura espera implícita global.
        Se aplica a todos los find_element del driver.
        NO mezclar con esperas explícitas para el mismo elemento.
        """
        driver.implicitly_wait(seconds)
        logger.info("Espera implícita configurada: %d segundos", seconds)
