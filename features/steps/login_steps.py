"""Step definitions de Behave para features/login.feature usando Page Objects."""

import logging

from behave import given, then, use_step_matcher, when

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

logger = logging.getLogger("bdd.login")


@given("que el usuario abre la página de inicio de sesión de SauceDemo")
def abrir_pagina_login(context):
    """Abre la URL de login de SauceDemo."""
    logger.info("Step Given: Abriendo página de login de SauceDemo")
    LoginPage(context.driver).abrir_pagina()


use_step_matcher("re")


@when(r'ingresa el usuario "(?P<usuario>[^"]*)" y la contraseña "(?P<password>[^"]*)"')
def ingresar_credenciales(context, usuario, password):
    """Completa usuario y contraseña (incluyendo vacíos) y envía el formulario."""
    logger.info("Step When: Intentando login con usuario='%s'", usuario)
    LoginPage(context.driver).login(usuario, password)


use_step_matcher("parse")


@then("es redirigido correctamente a la página de inventario")
def verificar_redireccion_inventario(context):
    """Verifica que el navegador se encuentre en la página de inventario."""
    logger.info("Step Then: Verificando redirección a la página de inventario")
    inventory_page = InventoryPage(context.driver)
    assert inventory_page.esta_en_pagina_inventario(), (
        "No se redirigió a la página de inventario tras un login válido"
    )


@then('visualiza un mensaje de error que contiene "{mensaje_esperado}"')
def verificar_mensaje_error(context, mensaje_esperado):
    """Verifica que el mensaje de error visible contenga el texto esperado."""
    logger.info(
        "Step Then: Verificando mensaje de error que contenga '%s'", mensaje_esperado
    )
    mensaje_actual = LoginPage(context.driver).obtener_mensajes_error()
    logger.info("Mensaje de error obtenido en pantalla: '%s'", mensaje_actual)
    assert mensaje_esperado in mensaje_actual, (
        f"Se esperaba '{mensaje_esperado}' en el error, pero se obtuvo: '{mensaje_actual}'"
    )
