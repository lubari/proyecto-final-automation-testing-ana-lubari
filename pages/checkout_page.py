"""Page Object para el flujo de Checkout de SauceDemo (pasos 1, 2 y confirmación)."""

import logging

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

logger = logging.getLogger("pages.checkout")


class CheckoutPage:
    """Encapsula los locators e interacciones del proceso de checkout."""

    _FIRST_NAME_INPUT = (By.ID, "first-name")
    _LAST_NAME_INPUT = (By.ID, "last-name")
    _POSTAL_CODE_INPUT = (By.ID, "postal-code")
    _CONTINUE_BUTTON = (By.ID, "continue")
    _FINISH_BUTTON = (By.ID, "finish")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    _COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        """Inicializa la página de checkout con el WebDriver y la espera explícita."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def esta_en_paso_datos(self):
        """Retorna True si la URL corresponde al paso 1 del checkout."""
        try:
            self.wait.until(EC.url_contains("checkout-step-one.html"))
            return True
        except TimeoutException:
            return False

    def esta_en_resumen(self):
        """Retorna True si la URL corresponde al paso 2 (resumen de compra)."""
        try:
            self.wait.until(EC.url_contains("checkout-step-two.html"))
            return True
        except TimeoutException:
            return False

    def esta_en_confirmacion(self):
        """Retorna True si la URL corresponde a la confirmación final de compra."""
        try:
            self.wait.until(EC.url_contains("checkout-complete.html"))
            return True
        except TimeoutException:
            return False

    def completar_datos_comprador(self, nombre, apellido, codigo_postal):
        """Completa los datos personales en el paso 1 del checkout y retorna self."""
        logger.info(
            "Completando datos de checkout: nombre='%s', apellido='%s', cp='%s'",
            nombre,
            apellido,
            codigo_postal,
        )
        campo_nombre = self.wait.until(
            EC.visibility_of_element_located(self._FIRST_NAME_INPUT)
        )
        campo_nombre.clear()
        campo_nombre.send_keys(nombre)

        campo_apellido = self.wait.until(
            EC.visibility_of_element_located(self._LAST_NAME_INPUT)
        )
        campo_apellido.clear()
        campo_apellido.send_keys(apellido)

        campo_cp = self.wait.until(
            EC.visibility_of_element_located(self._POSTAL_CODE_INPUT)
        )
        campo_cp.clear()
        campo_cp.send_keys(codigo_postal)
        return self

    def continuar(self):
        """Envía el formulario de datos personales del checkout y retorna self."""
        logger.info("Haciendo clic en Continue en el checkout")
        self.wait.until(EC.element_to_be_clickable(self._CONTINUE_BUTTON)).click()
        return self

    def finalizar_compra(self):
        """Confirma y finaliza la compra en el resumen del checkout y retorna self."""
        logger.info("Haciendo clic en Finish para confirmar la orden")
        self.wait.until(EC.element_to_be_clickable(self._FINISH_BUTTON)).click()
        return self

    def obtener_mensaje_confirmacion(self):
        """Retorna el encabezado de confirmación tras completar la orden."""
        encabezado = self.wait.until(
            EC.visibility_of_element_located(self._COMPLETE_HEADER)
        )
        logger.info("Mensaje de confirmación de compra: '%s'", encabezado.text)
        return encabezado.text

    def obtener_mensaje_error(self):
        """Retorna el mensaje de error visible cuando faltan datos en el checkout."""
        error = self.wait.until(
            EC.visibility_of_element_located(self._ERROR_MESSAGE)
        )
        logger.info("Mensaje de error en checkout: '%s'", error.text)
        return error.text
