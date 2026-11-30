"""Step definitions de Behave para features/cart.feature usando Page Objects."""

import logging

from behave import given, then, when

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

logger = logging.getLogger("bdd.cart")


@given('que el usuario inicia sesión automáticamente con "{usuario}"')
def iniciar_sesion_automatico(context, usuario):
    """Abre SauceDemo e inicia sesión con el usuario indicado."""
    logger.info("Step Given: Iniciando sesión automática con usuario='%s'", usuario)
    LoginPage(context.driver).abrir_pagina().login(usuario, "secret_sauce")
    inventory_page = InventoryPage(context.driver)
    assert inventory_page.esta_en_pagina_inventario(), (
        f"No se pudo iniciar sesión en el Background con '{usuario}'"
    )


@when('agrega el producto "{nombre_producto}" al carrito')
def agregar_producto_al_carrito(context, nombre_producto):
    """Agrega al carrito el producto indicado desde la página de inventario."""
    logger.info("Step When: Agregando producto '%s' al carrito", nombre_producto)
    InventoryPage(context.driver).agregar_producto(nombre_producto)


@then('el contador del carrito muestra "{cantidad_esperada}"')
def verificar_contador_carrito(context, cantidad_esperada):
    """Verifica que el badge numérico del carrito muestre la cantidad esperada."""
    logger.info(
        "Step Then: Verificando que el contador del carrito muestre '%s'",
        cantidad_esperada,
    )
    contador_actual = InventoryPage(context.driver).obtener_contador_carrito()
    logger.info("Contador actual del carrito: '%s'", contador_actual)
    assert contador_actual == cantidad_esperada, (
        f"Contador esperado '{cantidad_esperada}', obtenido '{contador_actual}'"
    )


@then('al abrir el carrito visualiza el producto "{nombre_producto}"')
def abrir_carrito_y_verificar_producto(context, nombre_producto):
    """Navega al carrito y verifica que contenga el producto indicado."""
    logger.info(
        "Step Then: Navegando al carrito y verificando producto '%s'", nombre_producto
    )
    cart_page = InventoryPage(context.driver).ir_al_carrito()
    assert cart_page.esta_en_pagina_carrito(), "No se navegó a la página del carrito"
    assert cart_page.contiene_producto(nombre_producto), (
        f"El producto '{nombre_producto}' no se encontró en el carrito"
    )


@then('visualiza también el producto "{nombre_producto}" en el carrito')
def verificar_producto_adicional_en_carrito(context, nombre_producto):
    """Verifica que un producto adicional también esté listado en el carrito actual."""
    logger.info(
        "Step Then: Verificando producto adicional '%s' en el carrito", nombre_producto
    )
    cart_page = CartPage(context.driver)
    assert cart_page.esta_en_pagina_carrito(), "No se encuentra en la página del carrito"
    assert cart_page.contiene_producto(nombre_producto), (
        f"El producto '{nombre_producto}' no se encontró en el carrito"
    )
