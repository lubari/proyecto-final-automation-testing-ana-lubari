Característica: Autenticación de usuarios en SauceDemo
  Como usuario de SauceDemo
  Quiero iniciar sesión con mis credenciales
  Para acceder al catálogo de productos o recibir un mensaje claro si hay un error

  Antecedentes:
    Dado que el usuario abre la página de inicio de sesión de SauceDemo

  @ui @smoke @login
  Escenario: Inicio de sesión exitoso con credenciales válidas
    Cuando ingresa el usuario "standard_user" y la contraseña "secret_sauce"
    Entonces es redirigido correctamente a la página de inventario

  @ui @login
  Esquema del escenario: Inicio de sesión fallido con datos inválidos o bloqueados
    Cuando ingresa el usuario "<usuario>" y la contraseña "<password>"
    Entonces visualiza un mensaje de error que contiene "<mensaje_esperado>"

    Ejemplos:
      | usuario          | password         | mensaje_esperado                     |
      | usuario_invalido | secret_sauce     | Username and password do not match   |
      | locked_out_user  | secret_sauce     | Sorry, this user has been locked out |
      |                  |                  | Username is required                 |
      | standard_user    | clave_incorrecta | Username and password do not match   |
