Característica: Funcionalidad del carrito de compras en SauceDemo
  Como cliente de SauceDemo
  Quiero agregar productos al carrito de compras
  Para confirmar que el contador y el contenido del carrito se actualizan correctamente

  Antecedentes:
    Dado que el usuario inicia sesión automáticamente con "standard_user"

  @ui @regression @cart
  Escenario: Agregar un producto al carrito y verificar contador
    Cuando agrega el producto "Sauce Labs Backpack" al carrito
    Entonces el contador del carrito muestra "1"
    Y al abrir el carrito visualiza el producto "Sauce Labs Backpack"

  @ui @regression @cart
  Escenario: Agregar múltiples productos al carrito y verificar contador
    Cuando agrega el producto "Sauce Labs Backpack" al carrito
    Y agrega el producto "Sauce Labs Bike Light" al carrito
    Entonces el contador del carrito muestra "2"
    Y al abrir el carrito visualiza el producto "Sauce Labs Backpack"
    Y visualiza también el producto "Sauce Labs Bike Light" en el carrito
