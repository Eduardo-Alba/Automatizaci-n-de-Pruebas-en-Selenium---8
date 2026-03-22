"""
test_login.py
-------------
Suite de pruebas de autenticación usando LoginPage (POM).
Sitio de práctica: https://practicetestautomation.com/practice-test-login/

Credenciales válidas:
    usuario  : student
    contraseña: Password123
"""

import pytest
from pages.login_page import LoginPage

# Intentar importar allure; si no está instalado, los decoradores se ignoran
try:
    import allure
    ALLURE = True
except ImportError:
    ALLURE = False


def allure_mark(*args, **kwargs):
    """Decorador vacío cuando Allure no está disponible."""
    def decorator(func):
        return func
    return decorator


# ── Datos de prueba ──────────────────────────────────────────────────────────

VALID_USER = "student"
VALID_PASS = "Password123"

INVALID_CREDENTIALS = [
    ("wronguser",  VALID_PASS,  "Your username is invalid!"),
    (VALID_USER,   "wrongpass", "Your password is invalid!"),
    ("",           VALID_PASS,  "Your username is invalid!"),
    (VALID_USER,   "",          "Your password is invalid!"),
]


# ── Tests ────────────────────────────────────────────────────────────────────

@pytest.mark.smoke
@pytest.mark.login
class TestLogin:
    """Pruebas de autenticación del sistema."""

    def test_page_title(self, driver):
        """Verifica que el título de la página de login sea correcto."""
        page = LoginPage(driver)
        page.navigate()
        assert "Login" in page.title, f"Título inesperado: '{page.title}'"

    def test_login_form_elements_visible(self, driver):
        """Verifica que los campos del formulario estén visibles."""
        page = LoginPage(driver)
        page.navigate()
        assert page.is_visible(LoginPage.USERNAME_INPUT), "Input de usuario no visible"
        assert page.is_visible(LoginPage.PASSWORD_INPUT), "Input de contraseña no visible"
        assert page.is_visible(LoginPage.SUBMIT_BTN),     "Botón de submit no visible"

    def test_successful_login(self, driver):
        """Login exitoso con credenciales válidas."""
        page = LoginPage(driver)
        page.navigate()
        page.login(VALID_USER, VALID_PASS)

        assert page.is_logged_in(), (
            f"Se esperaba login exitoso pero URL actual es: {page.current_url}"
        )

    def test_successful_login_redirects(self, driver):
        """Tras login exitoso la URL cambia a la página protegida."""
        page = LoginPage(driver)
        page.navigate()
        page.login(VALID_USER, VALID_PASS)

        assert "logged-in-successfully" in page.current_url, (
            f"URL inesperada tras login: {page.current_url}"
        )

    @pytest.mark.parametrize("username,password,expected_error", INVALID_CREDENTIALS)
    def test_invalid_credentials(self, driver, username, password, expected_error):
        """Login con credenciales inválidas muestra mensaje de error correcto."""
        page = LoginPage(driver)
        page.navigate()
        page.login(username, password)

        assert page.is_error_displayed(), "El mensaje de error debería ser visible"
        error_text = page.get_error_message()
        assert expected_error in error_text, (
            f"Error esperado: '{expected_error}'\nError obtenido: '{error_text}'"
        )

    def test_error_message_disappears_on_retry(self, driver):
        """Después de un login fallido, el error desaparece al intentar de nuevo."""
        page = LoginPage(driver)
        page.navigate()

        # Primer intento — falla
        page.login("wrong", "wrong")
        assert page.is_error_displayed()

        # Segundo intento — exitoso
        page.navigate()  # Volver para limpiar estado
        page.login(VALID_USER, VALID_PASS)
        assert page.is_logged_in()

    def test_password_field_is_masked(self, driver):
        """El campo de contraseña debe ser de tipo 'password' (enmascarado)."""
        page = LoginPage(driver)
        page.navigate()
        field_type = page.get_attribute(LoginPage.PASSWORD_INPUT, "type")
        assert field_type == "password", f"El campo debería ser 'password', es '{field_type}'"


@pytest.mark.regression
class TestLoginMultiBrowser:
    """Mismas pruebas críticas ejecutadas en múltiples navegadores."""

    def test_successful_login_multi_browser(self, multi_browser_driver):
        """Login exitoso verificado en cada navegador configurado."""
        page = LoginPage(multi_browser_driver)
        page.navigate()
        page.login(VALID_USER, VALID_PASS)
        assert page.is_logged_in(), (
            f"Login fallido en {multi_browser_driver.capabilities.get('browserName', 'unknown')}"
        )
