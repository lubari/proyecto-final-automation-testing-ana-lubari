"""Page Object para la página de inicio de sesión de SauceDemo."""

import logging

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

logger = logging.getLogger("pages.login")


class LoginPage:
    """Encapsula los locators e interacciones de la pantalla de login."""

    URL = "https://www.saucedemo.com/"

    _USERNAME_INPUT = (By.ID, "user-name")
    _PASSWORD_INPUT = (By.ID, "password")
    _LOGIN_BUTTON = (By.ID, "login-button")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        """Inicializa la página de login con el WebDriver y la espera explícita."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def abrir_pagina(self):
        """Navega a la URL de login de SauceDemo y retorna self para chaining."""
        logger.info("Abriendo página de login: %s", self.URL)
        self.driver.get(self.URL)
        return self

    def ingresar_usuario(self, usuario):
        """Limpia e ingresa el nombre de usuario en el formulario."""
        logger.info("Ingresando usuario: '%s'", usuario)
        campo_usuario = self.wait.until(
            EC.visibility_of_element_located(self._USERNAME_INPUT)
        )
        campo_usuario.clear()
        campo_usuario.send_keys(usuario)
        return self

    def ingresar_password(self, password):
        """Limpia e ingresa la contraseña en el formulario."""
        logger.info("Ingresando contraseña (longitud=%d)", len(password))
        campo_password = self.wait.until(
            EC.visibility_of_element_located(self._PASSWORD_INPUT)
        )
        campo_password.clear()
        campo_password.send_keys(password)
        return self

    def hacer_click_login(self):
        """Hace clic en el botón de inicio de sesión."""
        logger.info("Haciendo clic en el botón Login")
        self.wait.until(EC.element_to_be_clickable(self._LOGIN_BUTTON)).click()
        return self

    def obtener_mensajes_error(self):
        """Espera el banner de error de login y retorna su texto."""
        texto_error = self.wait.until(
            EC.visibility_of_element_located(self._ERROR_MESSAGE)
        )
        logger.info("Mensaje de error visible en login: '%s'", texto_error.text)
        return texto_error.text

    def login(self, usuario, password):
        """Completa el flujo de login ingresando usuario, contraseña y enviando el formulario."""
        return (
            self.ingresar_usuario(usuario)
            .ingresar_password(password)
            .hacer_click_login()
        )

    def esta_en_pagina_login(self):
        """Retorna True si el botón de login está visible en la página actual."""
        try:
            self.wait.until(EC.visibility_of_element_located(self._LOGIN_BUTTON))
            return True
        except TimeoutException:
            return False
