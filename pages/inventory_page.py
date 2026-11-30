"""Page Object para la página de catálogo/inventario de SauceDemo."""

import logging

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.cart_page import CartPage

logger = logging.getLogger("pages.inventory")


class InventoryPage:
    """Encapsula los locators e interacciones del catálogo de productos."""

    _INVENTORY_ITEM = (By.CLASS_NAME, "inventory_item")
    _ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    _ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    _ITEM_BUTTON = (By.TAG_NAME, "button")
    _MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    _LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    _SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    _CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def __init__(self, driver):
        """Inicializa la página de inventario con el WebDriver y la espera explícita."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def esta_en_pagina_inventario(self):
        """Retorna True si la URL actual corresponde al inventario."""
        try:
            self.wait.until(EC.url_contains("inventory.html"))
            return True
        except TimeoutException:
            return False

    def obtener_titulo_pagina(self):
        """Retorna el título HTML actual de la página."""
        return self.driver.title

    def obtener_productos(self):
        """Retorna la lista de elementos web correspondientes a los productos visibles."""
        return self.wait.until(
            EC.presence_of_all_elements_located(self._INVENTORY_ITEM)
        )

    def obtener_cantidad_productos(self):
        """Retorna la cantidad total de productos listados en el catálogo."""
        cantidad = len(self.obtener_productos())
        logger.info("Cantidad de productos en catálogo: %d", cantidad)
        return cantidad

    def obtener_nombre_primer_producto(self):
        """Retorna el nombre del primer producto del catálogo."""
        productos = self.obtener_productos()
        return productos[0].find_element(*self._ITEM_NAME).text

    def obtener_precio_primer_producto(self):
        """Retorna el precio formateado del primer producto del catálogo."""
        productos = self.obtener_productos()
        return productos[0].find_element(*self._ITEM_PRICE).text

    def menu_visible(self):
        """Retorna True si el botón del menú lateral es visible."""
        menu = self.wait.until(EC.visibility_of_element_located(self._MENU_BUTTON))
        return menu.is_displayed()

    def filtro_visible(self):
        """Retorna True si el selector de ordenamiento de productos es visible."""
        filtro = self.wait.until(EC.visibility_of_element_located(self._SORT_DROPDOWN))
        return filtro.is_displayed()

    def carrito_visible(self):
        """Retorna True si el ícono de acceso al carrito es visible."""
        carrito = self.wait.until(EC.visibility_of_element_located(self._CART_LINK))
        return carrito.is_displayed()

    def carrito_vacio(self):
        """Retorna True si no existe insignia numérica en el ícono del carrito."""
        badges = self.driver.find_elements(*self._CART_BADGE)
        return len(badges) == 0

    def agregar_producto(self, nombre):
        """Agrega al carrito el producto indicado por nombre y retorna self para chaining."""
        logger.info("Agregando producto al carrito por nombre: '%s'", nombre)
        productos = self.obtener_productos()
        for producto in productos:
            nombre_producto = producto.find_element(*self._ITEM_NAME).text
            if nombre_producto == nombre:
                producto.find_element(*self._ITEM_BUTTON).click()
                return self
        raise ValueError(f"No se encontró el producto en el catálogo: {nombre}")

    def agregar_primer_producto(self):
        """Agrega el primer producto del catálogo al carrito y retorna su nombre."""
        nombre = self.obtener_nombre_primer_producto()
        self.agregar_producto(nombre)
        return nombre

    def agregar_producto_por_xpath(self, xpath_boton):
        """Agrega un producto al carrito usando el XPath del botón y retorna self."""
        logger.info("Agregando producto al carrito por XPath: %s", xpath_boton)
        self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath_boton))).click()
        return self

    def obtener_contador_carrito(self):
        """Retorna el texto del contador de ítems del carrito."""
        return self.wait.until(
            EC.visibility_of_element_located(self._CART_BADGE)
        ).text

    def ir_al_carrito(self):
        """Navega a la página del carrito y retorna una instancia de CartPage."""
        logger.info("Navegando a la página del carrito")
        self.wait.until(EC.element_to_be_clickable(self._CART_LINK)).click()
        return CartPage(self.driver)

    def cerrar_sesion(self):
        """Abre el menú lateral, cierra sesión y retorna una instancia de LoginPage."""
        from pages.login_page import LoginPage

        logger.info("Cerrando sesión desde el menú lateral")
        self.wait.until(EC.element_to_be_clickable(self._MENU_BUTTON)).click()
        self.wait.until(EC.element_to_be_clickable(self._LOGOUT_LINK)).click()
        return LoginPage(self.driver)
