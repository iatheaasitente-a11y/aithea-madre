"""El compose de Hermes mantiene el aislamiento y el enrutado por entorno."""

from pathlib import Path

COMPOSE = Path("bots/bruno/docker-compose.yml").read_text(encoding="utf-8")
EJEMPLO = Path("bots/bruno/bruno.env.example").read_text(encoding="utf-8")


def test_enrutado_y_aislamiento():
    assert "HEIMDALL_MODELO_TEXTO: ${HEIMDALL_MODELO_TEXTO:-qwen3:30b}" in COMPOSE
    assert "HEIMDALL_MODELO_RESPALDO: ${HEIMDALL_MODELO_RESPALDO:-qwen3:8b}" in COMPOSE
    assert 'HEIMDALL_HERRAMIENTAS_OFICINA: "0"' in COMPOSE
    assert 'HEIMDALL_BUSQUEDA_PUBLICA: "1"' in COMPOSE
    assert 'HEIMDALL_BUSQUEDA_URL: ""' in COMPOSE
    assert 'HEIMDALL_BUSQUEDA_TIMEOUT: "5"' in COMPOSE
    assert 'HEIMDALL_BUSQUEDA_MAX_BYTES: "16384"' in COMPOSE
    assert "HEIMDALL_BUSQUEDA_URL=" in EJEMPLO
    assert "hermes_bruno_datos:/app/data" in COMPOSE
    assert "metricas-bots:/metricas" not in COMPOSE
    assert "metricas-bots:/metricas:ro" not in COMPOSE
    assert "source: metricas-bots" in COMPOSE
    assert "target: /metricas/hermes" in COMPOSE
    assert "subpath: hermes" in COMPOSE
    assert "HEIMDALL_METRICAS_RUTA: /metricas/hermes/metricas-bot.json" in COMPOSE
    assert "name: win1_metricas-bots" in COMPOSE
    assert "name: hermes_bruno_red" in COMPOSE
    assert "- win1_default" not in COMPOSE
    assert "HEIMDALL_OLLAMA_URL:" not in COMPOSE
    assert "HEIMDALL_OLLAMA_URL=" in EJEMPLO
    assert "HEIMDALL_HERRAMIENTAS_OFICINA=0" in EJEMPLO or "queda en 0" in EJEMPLO
    assert "mem_limit: 512m" in COMPOSE
    assert "memswap_limit: 512m" in COMPOSE
    assert "read_only: true" in COMPOSE
    assert "cap_drop:" in COMPOSE
    assert "- ALL" in COMPOSE
    assert 'HEIMDALL_DATABASE", ""' in COMPOSE
    assert "mode=ro" in COMPOSE
    assert "interval: 30s" in COMPOSE
    lineas = COMPOSE.splitlines()
    inicio = next(i for i, linea in enumerate(lineas) if "import os, sqlite3, sys" in linea)
    orden = "\n".join(lineas[inicio : inicio + 8])
    assert "telegram" not in orden.casefold()
    assert "token" not in orden.casefold()
    assert "mode=ro" in orden
    assert "pragma quick_check" in orden


def test_hermes_tiene_su_identidad():
    """P106: el mismo código que Heimdall, pero se presenta como Hermes."""
    assert "HEIMDALL_ASISTENTE: hermes" in COMPOSE
