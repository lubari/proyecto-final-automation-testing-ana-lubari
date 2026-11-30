"""Tests POM del flujo de Checkout (compra completa E2E y escenario negativo)."""

import pytest

from pages.inventory_page import InventoryPage


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.e2e
@pytest.mark.checkout
def test_checkout_compra_completa_exitosa(usuario_logueado):
    """Recorre el flujo completo de compra desde inventario hasta la confirmación de orden."""
    inventory_page = InventoryPage(usuario_logueado)
    nombre_producto = inventory_page.agregar_primer_producto()

    cart_page = inventory_page.ir_al_carrito()
    assert cart_page.esta_en_pagina_carrito()
    assert cart_page.contiene_producto(nombre_producto)

    checkout_page = cart_page.ir_a_checkout()
    assert checkout_page.esta_en_paso_datos(), "No se navegó al paso 1 de checkout"

    checkout_page.completar_datos_comprador("Ana", "Lubari", "1425").continuar()
    assert checkout_page.esta_en_resumen(), "No se avanzó al resumen de compra"

    checkout_page.finalizar_compra()
    assert checkout_page.esta_en_confirmacion(), "No se completó el checkout"
    assert "Thank you for your order!" in checkout_page.obtener_mensaje_confirmacion()


@pytest.mark.regression
@pytest.mark.checkout
def test_checkout_campos_obligatorios_vacios(usuario_logueado):
    """Escenario negativo: verifica el error cuando se intenta continuar sin completar datos."""
    inventory_page = InventoryPage(usuario_logueado)
    inventory_page.agregar_primer_producto()

    cart_page = inventory_page.ir_al_carrito()
    checkout_page = cart_page.ir_a_checkout()
    assert checkout_page.esta_en_paso_datos()

    checkout_page.completar_datos_comprador("", "", "").continuar()
    mensaje_error = checkout_page.obtener_mensaje_error()
    assert "First Name is required" in mensaje_error, (
        f"Mensaje de error inesperado en checkout: '{mensaje_error}'"
    )
