"""Wrapper de Pytest para ejecutar la suite BDD de Behave mediante subprocess.run()."""

import json
import logging
import os
from pathlib import Path
import subprocess
import sys

import pytest

logger = logging.getLogger("suite.behave")
BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"


def _ejecutar_behave(nombre_reporte, tags=None):
    """Ejecuta Behave en un subproceso generando reportes JSON y pretty."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    ruta_json = REPORTS_DIR / f"{nombre_reporte}.json"
    ruta_pretty = REPORTS_DIR / f"{nombre_reporte}_pretty.txt"

    comando = [
        sys.executable,
        "-m",
        "behave",
        "-f",
        "json",
        "-o",
        str(ruta_json),
        "-f",
        "pretty",
        "-o",
        str(ruta_pretty),
        "-f",
        "pretty",
    ]
    if tags:
        comando.extend(["--tags", tags])

    logger.info("Ejecutando Behave desde Pytest: %s", " ".join(comando))
    resultado = subprocess.run(
        comando,
        cwd=str(BASE_DIR),
        env=os.environ.copy(),
        capture_output=True,
        text=True,
        check=False,
    )

    if resultado.stdout:
        logger.info("Salida pretty de Behave (%s):\n%s", nombre_reporte, resultado.stdout)
    if resultado.stderr:
        logger.warning("Stderr de Behave (%s):\n%s", nombre_reporte, resultado.stderr)

    return resultado, ruta_json, ruta_pretty


def _validar_reportes_behave(resultado, ruta_json, ruta_pretty):
    """Valida código de salida 0 y existencia/integridad de reportes JSON y pretty."""
    assert resultado.returncode == 0, (
        f"Behave falló con código {resultado.returncode}.\n"
        f"STDOUT:\n{resultado.stdout}\nSTDERR:\n{resultado.stderr}"
    )

    assert ruta_json.exists() and ruta_json.stat().st_size > 0, (
        f"No se generó el reporte JSON en {ruta_json}"
    )
    datos_json = json.loads(ruta_json.read_text(encoding="utf-8"))
    assert isinstance(datos_json, list) and len(datos_json) > 0, (
        "El reporte JSON de Behave no contiene features ejecutados"
    )
    features_pasados = [f for f in datos_json if f.get("status") == "passed"]
    assert len(features_pasados) > 0, (
        "Ningún feature pasó en el reporte JSON de Behave"
    )

    assert ruta_pretty.exists() and ruta_pretty.stat().st_size > 0, (
        f"No se generó el reporte pretty en {ruta_pretty}"
    )


@pytest.mark.bdd
@pytest.mark.ui
@pytest.mark.smoke
def test_behave_smoke():
    """Ejecuta los escenarios BDD etiquetados con @smoke y valida reportes JSON y pretty."""
    resultado, ruta_json, ruta_pretty = _ejecutar_behave(
        nombre_reporte="behave_smoke",
        tags="@smoke",
    )
    _validar_reportes_behave(resultado, ruta_json, ruta_pretty)


@pytest.mark.bdd
@pytest.mark.ui
@pytest.mark.regression
def test_behave_regression():
    """Ejecuta los escenarios BDD etiquetados con @regression y valida reportes JSON y pretty."""
    resultado, ruta_json, ruta_pretty = _ejecutar_behave(
        nombre_reporte="behave_regression",
        tags="@regression",
    )
    _validar_reportes_behave(resultado, ruta_json, ruta_pretty)


@pytest.mark.bdd
@pytest.mark.ui
def test_behave_suite_completa():
    """Ejecuta toda la suite BDD (login + carrito) y genera reports/behave.json y pretty."""
    resultado, ruta_json, ruta_pretty = _ejecutar_behave(
        nombre_reporte="behave",
    )
    _validar_reportes_behave(resultado, ruta_json, ruta_pretty)
