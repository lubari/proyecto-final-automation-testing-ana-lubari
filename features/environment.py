"""Configuración global de Behave: ciclo de vida del WebDriver, logging y capturas."""

from datetime import datetime
import logging
import os
from pathlib import Path
import re
import sys

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

REPORTS_DIR = BASE_DIR / "reports"
SCREENS_DIR = REPORTS_DIR / "screens"
LOGS_DIR = BASE_DIR / "logs"
LOG_FILE = LOGS_DIR / "suite.log"


def _configurar_logging():
    """Configura el logger unificado de Behave hacia logs/suite.log con nivel INFO+."""
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("bdd")
    logger.setLevel(logging.INFO)

    ya_configurado = any(
        isinstance(handler, logging.FileHandler)
        and Path(handler.baseFilename) == LOG_FILE
        for handler in logger.handlers
    )
    if not ya_configurado:
        file_handler = logging.FileHandler(LOG_FILE, mode="a", encoding="utf-8")
        file_handler.setLevel(logging.INFO)
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger


def _limpiar_nombre_archivo(texto):
    """Convierte un nombre de escenario o step en un fragmento seguro para archivo."""
    limpio = re.sub(r"[^a-zA-Z0-9_-]+", "_", texto).strip("_")
    return limpio[:60] or "step"


def before_all(context):
    """Configura logging, carpetas de evidencia e inicializa WebDriver una sola vez."""
    context.logger = _configurar_logging()
    SCREENS_DIR.mkdir(parents=True, exist_ok=True)
    context.screens_dir = SCREENS_DIR

    chrome_options = Options()
    chrome_options.add_argument("--incognito")
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--disable-notifications")

    if os.getenv("CI", "").lower() == "true" or os.getenv("HEADLESS", "").lower() == "true":
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--window-size=1920,1080")

    context.logger.info("before_all: Inicializando Chrome WebDriver para suite BDD")
    service = Service()
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.implicitly_wait(5)
    driver.set_page_load_timeout(25)
    context.driver = driver


def before_scenario(context, scenario):
    """Limpia sesión y almacenamiento del navegador entre escenarios para aislarlos."""
    context.current_scenario_name = scenario.name
    context.logger.info("Iniciando escenario BDD: %s", scenario.name)

    driver = getattr(context, "driver", None)
    if driver is not None:
        try:
            driver.delete_all_cookies()
            if driver.current_url.startswith("http"):
                driver.execute_script("window.localStorage.clear();")
                driver.execute_script("window.sessionStorage.clear();")
        except Exception as exc:  # pragma: no cover - protección en primer arranque
            context.logger.warning("No se pudo limpiar estado previo del navegador: %s", exc)


def after_step(context, step):
    """Captura screenshot automático en reports/screens/ cuando falla un step."""
    fallo = step.status == "failed" or getattr(step.status, "name", "") == "failed"
    if not fallo:
        return

    driver = getattr(context, "driver", None)
    if driver is None:
        return

    SCREENS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    escenario = _limpiar_nombre_archivo(getattr(context, "current_scenario_name", "scenario"))
    paso = _limpiar_nombre_archivo(step.name)
    ruta_captura = SCREENS_DIR / f"FAIL_{escenario}__{paso}_{timestamp}.png"

    try:
        driver.save_screenshot(str(ruta_captura))
        context.logger.error(
            "Step fallido '%s' — screenshot guardado en: %s", step.name, ruta_captura
        )
    except Exception as exc:  # pragma: no cover - protección ante cierre inesperado
        context.logger.error("No se pudo guardar el screenshot del fallo: %s", exc)


def after_all(context):
    """Cierra el WebDriver y libera los recursos al finalizar la ejecución."""
    driver = getattr(context, "driver", None)
    if driver is not None:
        context.logger.info("after_all: Cerrando Chrome WebDriver y limpiando recursos")
        try:
            driver.quit()
        finally:
            context.driver = None
