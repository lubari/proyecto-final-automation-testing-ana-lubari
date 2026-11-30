# proyecto-final-automation-testing-ana-lubari

Framework integral de automatización de pruebas **UI (Selenium WebDriver + POM)**, **Data-Driven (CSV/JSON)**, **API REST (Requests + Faker)**, **BDD (Gherkin + Behave)**, **Reportes HTML / JSON**, **Logging unificado** e **Integración Continua (GitHub Actions)**.

---

## 🎯 Propósito del Proyecto

Diseñar e implementar un framework de QA Automation escalable, mantenible y listo para demostración al cliente que cubre de extremo a extremo:

1. **Pruebas UI sobre [SauceDemo](https://www.saucedemo.com/):**
   - Autenticación positiva y negativa (credenciales válidas, inválidas, usuario bloqueado, campos vacíos).
   - Verificación del catálogo de productos y controles de interfaz.
   - Gestión del carrito (estado inicial, agregado, eliminación y verificación de contador).
   - Flujo completo de **Checkout** (compra exitosa hasta `"Thank you for your order!"` y validación negativa de campos obligatorios) y cierre de sesión.
   - **Data-Driven Testing** leyendo escenarios externos desde `datos/login.csv` y `datos/productos.json`.
   - **BDD con Gherkin en español** (`features/login.feature` y `features/cart.feature`) integrado con `pytest` mediante `tests_behave/`.
2. **Pruebas de API REST sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/) y [ReqRes](https://reqres.in/):**
   - Cobertura de métodos HTTP (`GET`, `POST`, `PATCH`, `DELETE`).
   - Validación de códigos de estado (`200`, `201`, `400`, `404`), esquema JSON, tipos de datos y tiempo de respuesta.
   - Encadenamiento de peticiones (`POST /posts` → `PATCH /posts/{id}` → `DELETE /posts/{id}`) con datos sintéticos generados con **Faker**.
3. **Evidencia, Trazabilidad y CI/CD:**
   - Reporte HTML autocontenido (`reports/report.html`) con capturas automáticas ante fallos UI.
   - Reportes BDD en formato JSON (`reports/behave.json`) y `pretty`.
   - Log unificado (`logs/suite.log`) con nivel `INFO+` y timestamps para UI, API y BDD.
   - Pipeline en **GitHub Actions** que ejecuta la suite automáticamente en cada `push`/`pull_request` y adjunta los reportes y logs como artefactos.

---

## 🛠️ Tecnologías Utilizadas

- **Python 3.10+**: lenguaje base del framework.
- **Selenium WebDriver 4+**: automatización de navegador en Google Chrome (gestionado con Selenium Manager) y esperas explícitas (`WebDriverWait`).
- **pytest**: runner principal, fixtures con aislamiento (`scope="function"`), parametrización y marcadores estrictos (`--strict-markers`).
- **pytest-html**: generación automática de reportes HTML autocontenidos con capturas incrustadas en base64.
- **pytest-rerunfailures**: reintento automático configurable ante inestabilidades transitorias.
- **Requests**: cliente HTTP para pruebas de API REST.
- **Faker**: generación de datos sintéticos dinámicos para pruebas CRUD.
- **Behave**: ejecución de escenarios BDD en Gherkin en español reutilizando los Page Objects.
- **GitHub Actions**: integración continua y almacenamiento de artefactos de ejecución.

---

## 🗂️ Estructura del Proyecto

```text
proyecto-final-automation-testing-ana-lubari/
├── .github/
│   └── workflows/
│       └── tests.yml                  # Pipeline CI en GitHub Actions + artefactos
├── datos/
│   ├── login.csv                      # Casos data-driven de autenticación
│   └── productos.json                 # Productos y locators XPath para carrito
├── features/
│   ├── environment.py                 # Hooks Behave (before_all, before_scenario, after_step, after_all)
│   ├── login.feature                  # Escenarios Gherkin de login (@ui, @smoke)
│   ├── cart.feature                   # Escenarios Gherkin de carrito (@ui, @regression)
│   └── steps/
│       ├── login_steps.py             # Conectores BDD -> LoginPage / InventoryPage
│       └── cart_steps.py              # Conectores BDD -> InventoryPage / CartPage
├── pages/
│   ├── login_page.py                  # Page Object de Login
│   ├── inventory_page.py              # Page Object de Catálogo / Inventario
│   ├── cart_page.py                   # Page Object de Carrito
│   └── checkout_page.py               # Page Object de Checkout
├── tests/
│   ├── test_login.py                  # Tests UI de login y parametrización
│   ├── test_catalog.py                # Tests UI de catálogo
│   ├── test_cart.py                   # Tests UI de carrito
│   ├── test_checkout.py               # Tests UI de checkout (éxito y error)
│   ├── test_e2e.py                    # Flujo completo UI E2E + logout
│   ├── test_login_csv.py              # Tests data-driven desde datos/login.csv
│   └── test_carrito_json.py           # Tests data-driven desde datos/productos.json
├── tests_api/
│   ├── test_post_lifecycle.py         # GET (200/404) y CRUD encadenado (POST/PATCH/DELETE) en JSONPlaceholder
│   ├── test_login_api.py              # POST /api/login parametrizado en ReqRes
│   ├── test_users_api.py              # GET /api/users y validación de avatar .jpg en ReqRes
│   └── test_create_user_api.py        # POST /api/users parametrizado en ReqRes
├── tests_behave/
│   └── test_behave_suite.py           # Wrapper de Pytest que ejecuta Behave vía subprocess.run()
├── utils/
│   ├── datos.py                       # Lectores de CSV y JSON
│   └── api_utils.py                   # Cliente HTTP reutilizable con logging unificado
├── reports/                           # Reportes HTML, JSON, pretty y capturas (versionada con .gitkeep)
├── logs/                              # Log unificado suite.log (versionada con .gitkeep)
├── conftest.py                        # Fixtures globales, metadata HTML y hook de capturas
├── pytest.ini                         # Configuración de pytest, marcadores, reporte HTML y logging
├── behave.ini                         # Configuración de Behave (idioma es, tags y formatos)
├── requirements.txt                   # Dependencias del proyecto
└── README.md
```

---

## ⚙️ Cómo Instalar las Dependencias

### 1. Requisitos previos
- **Python 3.10+**
- **Google Chrome** instalado (Selenium 4+ descarga y gestiona ChromeDriver automáticamente).

### 2. Clonar el repositorio
```bash
git clone https://github.com/lubari/proyecto-final-automation-testing-ana-lubari.git
cd proyecto-final-automation-testing-ana-lubari
```

### 3. Crear y activar entorno virtual (recomendado)
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Instalar dependencias
```bash
pip install -r requirements.txt
```
*(En Linux sin entorno virtual, agregá `--break-system-packages`).*

---

## 🚀 Cómo Ejecutar las Pruebas

> **Modo headless:** anteponé `HEADLESS=true` a cualquier comando para correr Chrome sin ventana gráfica (se activa automáticamente cuando `CI=true`).

### Ejecutar la suite principal (UI + API JSONPlaceholder + BDD)
```bash
HEADLESS=true pytest tests/ tests_api/test_post_lifecycle.py tests_behave/
```

### Ejecutar todas las pruebas (incluyendo ReqRes)
```bash
HEADLESS=true pytest
```

### Ejecutar por módulo o marcador
```bash
# Ver marcadores disponibles
pytest --markers

# Por marcador
HEADLESS=true pytest -m smoke
HEADLESS=true pytest -m regression
HEADLESS=true pytest -m checkout
HEADLESS=true pytest -m e2e
pytest -m api
HEADLESS=true pytest -m bdd

# Por archivo específico
HEADLESS=true pytest tests/test_login_csv.py
HEADLESS=true pytest tests/test_carrito_json.py
HEADLESS=true pytest tests/test_checkout.py
pytest tests_api/test_post_lifecycle.py
HEADLESS=true pytest tests_behave/
```

### Ejecutar BDD directamente con Behave
```bash
# Verificar reconocimiento de features y steps
behave --dry-run

# Ejecutar toda la suite BDD (usa behave.ini: idioma es, JSON + pretty)
HEADLESS=true behave

# Filtrar por tags
HEADLESS=true behave -t @smoke
HEADLESS=true behave -t @regression

# Generar explícitamente reports/behave.json y salida pretty
HEADLESS=true behave -f json -o reports/behave.json -f pretty
```

---

## 📊 Cómo Interpretar los Reportes Generados

Cada ejecución genera evidencia estructurada en `reports/` y `logs/`:

1. **Reporte HTML de Pytest (`reports/report.html`):**
   - Es un archivo **autocontenido** (podés abrirlo directamente en cualquier navegador con `xdg-open reports/report.html` sin archivos externos).
   - **Sección Environment:** muestra metadata de la corrida (Autor, Proyecto, versión de Python, plugins).
   - **Summary:** totales de tests `Passed`, `Failed`, `Skipped`, `Errors` y `Rerun`, junto con la duración total.
   - **Results Table:** lista cada test con su resultado, duración y detalle desplegable (logs capturados, traceback en caso de fallo y **captura de pantalla PNG incrustada** automáticamente para fallos UI).
2. **Capturas de pantalla en fallos (`reports/screenshots/` y `reports/screens/`):**
   - `reports/screenshots/`: PNGs generados por el hook de `conftest.py` ante fallos UI en Pytest (`<nombre_test>_<YYYYMMDD_HHMMSS>.png`).
   - `reports/screens/`: PNGs generados por `after_step()` en `features/environment.py` ante fallos en Behave (`FAIL_<escenario>__<step>_<YYYYMMDD_HHMMSS>.png`).
3. **Reportes BDD (`reports/behave.json`, `reports/behave_smoke.json`, `reports/behave_regression.json` y `reports/*_pretty.txt`):**
   - Los archivos **`.json`** contienen el detalle estructurado por `Feature`, `Scenario` y `Step` (estado `passed`/`failed`/`skipped` y duración), útiles para integración con dashboards o herramientas externas.
   - Los archivos **`_pretty.txt`** presentan la lectura en lenguaje natural Gherkin pensada para perfiles de negocio y QA funcional.
4. **Log unificado (`logs/suite.log`):**
   - Registra cronológicamente con formato `YYYY-MM-DD HH:MM:SS [NIVEL] módulo - mensaje` todos los eventos `INFO+`:
     - `suite`: apertura/cierre de Chrome y resultado de cada test con su duración.
     - `pages.*`: acciones ejecutadas en `LoginPage`, `InventoryPage`, `CartPage` y `CheckoutPage`.
     - `api`: cada petición HTTP (`GET`, `POST`, `PATCH`, `DELETE`), URL, código de estado y tiempo de respuesta.
     - `bdd.*`: ejecución paso a paso de los escenarios Gherkin y rutas de screenshots ante fallos.
5. **Artefactos en GitHub Actions:**
   - En la pestaña **Actions** del repositorio, cada corrida del workflow `QA Automation Suite (UI & API)` adjunta dos artefactos descargables (incluso si algún test falla gracias a `if: always()`):
     - `qa-html-report`: carpeta `reports/` completa (`report.html`, JSONs de Behave, salidas `pretty` y capturas).
     - `qa-suite-logs`: carpeta `logs/` con `suite.log`.

---

## 👤 Autor

**Ana Victoria Lubari**
Proyecto Final — Curso de Automatización de Testing (QA Automation).
