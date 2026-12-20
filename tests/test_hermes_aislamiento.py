"""El compose de Hermes mantiene el aislamiento y el enrutado por entorno."""

from pathlib import Path

COMPOSE = Path("bots/bruno/docker-compose.yml").read_text(encoding="utf-8")
EJEMPLO = Path("bots/bruno/bruno.env.example").read_text(encoding="utf-8")


def test_enrutado_y_aislamiento():
    assert "HEIMDALL_MODELO_TEXTO: ${HEIMDALL_MODELO_TEXTO:-qwen3:30b}" in COMPOSE
    assert "HEIMDALL_MODELO_RESPALDO: ${HEIMDALL_MODELO_RESPALDO:-qwen3:8b}" in COMPOSE
    assert 'HEIMDALL_HERRAMIENTAS_OFICINA: "0"' in COMPOSE
    assert "hermes_bruno_datos:/app/data" in COMPOSE
    assert "name: hermes_bruno_red" in COMPOSE
    assert "- win1_default" not in COMPOSE
    assert "HEIMDALL_OLLAMA_URL:" not in COMPOSE
    assert "HEIMDALL_OLLAMA_URL=" in EJEMPLO
    assert "HEIMDALL_HERRAMIENTAS_OFICINA=0" in EJEMPLO or "queda en 0" in EJEMPLO
