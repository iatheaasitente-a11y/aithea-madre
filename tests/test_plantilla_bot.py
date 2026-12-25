"""La plantilla aísla el bot y no guarda secretos ni datos personales."""

import re
import sqlite3
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
PLANTILLA = RAIZ / "plantilla-bot"
COMPOSE = (PLANTILLA / "docker-compose.yml").read_text(encoding="utf-8")
HERMES = next((RAIZ / "bots").glob("*/docker-compose.yml")).read_text(encoding="utf-8")
EJEMPLO = (PLANTILLA / "bot.env.example").read_text(encoding="utf-8")
PROHIBIDO = re.compile(r"(?:\d{1,3}\.){3}\d{1,3}|\b\d{6,}\b|ghp_|github_pat_|xoxb-|sk-")


def _orden_salud(texto: str) -> str:
    """El programa del healthcheck, sea una línea entre comillas o un bloque."""
    marca = "import os, sqlite3, sys"
    if marca not in texto:
        raise AssertionError("falta la orden del healthcheck")
    crudo = texto[texto.index(marca) :].splitlines()
    prefijo = texto[: texto.index(marca)].splitlines()[-1]
    base = len(prefijo) - len(prefijo.lstrip(" "))
    orden = [crudo[0].strip().strip("'")]
    for linea in crudo[1:]:
        if not linea.strip():
            break
        espacios = len(linea) - len(linea.lstrip(" "))
        if espacios < base:
            break
        orden.append(linea[base:])
    return "\n".join(orden)


def test_contrato_de_aislamiento():
    assert "image: heimdall:local" in COMPOSE
    assert "pull_policy: never" in COMPOSE
    assert "read_only: true" in COMPOSE
    assert "cap_drop:" in COMPOSE
    assert "- ALL" in COMPOSE
    assert "mem_limit: 512m" in COMPOSE
    assert "memswap_limit: 512m" in COMPOSE
    assert 'HEIMDALL_HERRAMIENTAS_OFICINA: "0"' in COMPOSE
    assert 'HEIMDALL_BUSQUEDA_PUBLICA: "1"' in COMPOSE
    assert 'HEIMDALL_BUSQUEDA_URL: ""' in COMPOSE
    assert 'HEIMDALL_BUSQUEDA_TIMEOUT: "5"' in COMPOSE
    assert 'HEIMDALL_BUSQUEDA_MAX_BYTES: "16384"' in COMPOSE
    assert 'HEIMDALL_HERRAMIENTAS_OFICINA: "0"' in HERMES
    assert 'HEIMDALL_BUSQUEDA_URL: ""' in HERMES
    assert "HEIMDALL_LLM: ollama" in COMPOSE
    assert "HEIMDALL_MODELO_TEXTO: qwen3:30b" in COMPOSE
    assert "HEIMDALL_MODELO_RESPALDO: qwen3:8b" in COMPOSE
    assert "HEIMDALL_OLLAMA_RESPALDO_URL: http://host.docker.internal:11434" in COMPOSE
    assert "HEIMDALL_OLLAMA_URL:" not in COMPOSE
    assert (
        "C:/oficina/secretos/${BOT_SLUG:?falta el nombre corto del bot}.env" in COMPOSE
    )
    assert "name: bot_${BOT_SLUG:?falta el nombre corto del bot}_red" in COMPOSE
    assert "name: bot_${BOT_SLUG:?falta el nombre corto del bot}_datos" in COMPOSE
    assert "container_name: bot-${BOT_SLUG:?falta el nombre corto del bot}" in COMPOSE
    assert "win1_default" not in COMPOSE
    assert "aithea_voz" not in COMPOSE
    assert "nube" not in COMPOSE
    assert "ports:" not in COMPOSE
    assert _orden_salud(COMPOSE) == _orden_salud(HERMES)


def test_ejemplo_sin_valores():
    assert "HEIMDALL_OLLAMA_URL=" in EJEMPLO
    for linea in EJEMPLO.splitlines():
        if linea.startswith(("TELEGRAM_", "HEIMDALL_")):
            assert linea.endswith("="), linea


def test_sin_datos_personales_en_la_plantilla():
    admitidos = {".py", ".md", ".yml", ".example"}
    for ruta in PLANTILLA.rglob("*"):
        if not ruta.is_file():
            continue
        if ruta.suffix not in admitidos and ruta.name != ".gitignore":
            continue
        texto = ruta.read_text(encoding="utf-8")
        assert PROHIBIDO.search(texto) is None, ruta.name


def test_salud_sin_base(monkeypatch, tmp_path):
    monkeypatch.setenv("HEIMDALL_DATABASE", str(tmp_path / "ausente.sqlite3"))
    with pytest.raises(SystemExit) as salida:
        exec(_orden_salud(COMPOSE), {})  # noqa: S102
    assert salida.value.code == 0


def test_salud_base_legible(monkeypatch, tmp_path):
    ruta = tmp_path / "heimdall.sqlite3"
    conexion = sqlite3.connect(ruta)
    conexion.execute("select 1")
    conexion.close()
    monkeypatch.setenv("HEIMDALL_DATABASE", str(ruta))
    exec(_orden_salud(COMPOSE), {})  # noqa: S102


def test_salud_base_corrupta(monkeypatch, tmp_path):
    ruta = tmp_path / "heimdall.sqlite3"
    ruta.write_bytes(b"no es una base")
    monkeypatch.setenv("HEIMDALL_DATABASE", str(ruta))
    with pytest.raises(sqlite3.DatabaseError):
        exec(_orden_salud(COMPOSE), {})  # noqa: S102
