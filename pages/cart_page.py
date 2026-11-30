"""Page Object para la página del carrito de compras de SauceDemo."""

import logging

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

logger = logging.getLogger("pages.cart")


class CartPage:
    """Encapsula los locators e interacciones del carrito de compras."""

    _CART_ITEM = (By.CLASS_NAME, "cart_item")
    _ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    _ITEM_BUTTON = (By.TAG_NAME, "button")
    _CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    _CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        """Inicializa la página del carrito con el WebDriver y la espera explícita."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def esta_en_pagina_carrito(self):
        """Retorna True si la URL actual corresponde al carrito."""
        try:
            self.wait.until(EC.url_contains("cart.html"))
            return True
        except TimeoutException:
            return False

    def obtener_productos_carrito(self):
        """Retorna la lista de elementos web de los productos presentes en el carrito."""
        return self.driver.find_elements(*self._CART_ITEM)

    def obtener_cantidad_productos(self):
        """Retorna la cantidad de productos actualmente en el carrito."""
        cantidad = len(self.obtener_productos_carrito())
        logger.info("Cantidad de productos en carrito: %d", cantidad)
        return cantidad

    def obtener_nombres_productos(self):
        """Retorna una lista con los nombres de los productos presentes en el carrito."""
        items = self.obtener_productos_carrito()
        return [item.find_element(*self._ITEM_NAME).text for item in items]

    def contiene_producto(self, nombre):
        """Retorna True si el producto indicado se encuentra en el carrito."""
        return nombre in self.obtener_nombres_productos()

    def eliminar_producto(self, nombre):
        """Elimina del carrito el producto indicado por nombre y retorna self para chaining."""
        logger.info("Eliminando producto del carrito: '%s'", nombre)
        items = self.obtener_productos_carrito()
        for item in items:
            nombre_item = item.find_element(*self._ITEM_NAME).text
            if nombre_item == nombre:
                item.find_element(*self._ITEM_BUTTON).click()
                return self
        raise ValueError(f"No se encontró el producto '{nombre}' en el carrito")

    def continuar_comprando(self):
        """Regresa a la página de inventario y retorna una instancia de InventoryPage."""
        from pages.inventory_page import InventoryPage

        logger.info("Volviendo al catálogo desde el carrito")
        self.wait.until(
            EC.element_to_be_clickable(self._CONTINUE_SHOPPING_BUTTON)
        ).click()
        return InventoryPage(self.driver)

    def ir_a_checkout(self):
        """Avanza al formulario de checkout y retorna una instancia de CheckoutPage."""
        from pages.checkout_page import CheckoutPage

        logger.info("Avanzando del carrito al proceso de checkout")
        self.wait.until(EC.element_to_be_clickable(self._CHECKOUT_BUTTON)).click()
        return CheckoutPage(self.driver)
