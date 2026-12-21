"""P104: el script de alta sigue las reglas de la plantilla y nunca enseña secretos."""

import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ALTA = (RAIZ / "plantilla-bot" / "alta.ps1").read_text(encoding="utf-8")
README = (RAIZ / "plantilla-bot" / "README.md").read_text(encoding="utf-8")


def test_slug_sin_nombres_ni_numeros_largos():
    assert "'^[a-z][a-z0-9-]{1,19}$'" in ALTA
    assert "'\\d{4,}'" in ALTA


def test_no_lee_ni_imprime_el_fichero_de_secretos():
    assert "Get-Content" not in ALTA
    assert not re.search(r"(?i)write-(output|host)[^\n]*\$(id|texto|salida)\b", ALTA)
    assert "Remove-Variable id, salida, texto" in ALTA
    assert "2>$null | Out-String" in ALTA   # el id no sale por la consola


def test_mismo_aislamiento_y_comprobacion_final():
    assert 'docker compose -p $proyecto up -d' in ALTA
    assert "verificar_bot.py" in ALTA
    assert "exit (Verificar)" in ALTA
    for red in ("aithea_voz", "win1_default"):
        assert red not in ALTA
    assert "oficina-mcp" in README and "aithea_voz" in README


def test_lista_de_comprobacion_en_el_readme():
    assert "## Lista de comprobación antes de dar el bot" in README
    assert README.count("- [ ]") >= 6


def test_sin_secretos_ni_ips():
    assert not re.search(r"(?:\d{1,3}\.){3}\d{1,3}|ghp_|github_pat_|xoxb-|sk-", ALTA)


def test_revision_grok_exit_entero_y_sin_tty():
    # «exit» recibe un entero: el informe va a Out-Host y la función devuelve solo el código
    assert "| Out-Host" in ALTA
    assert "return [int]$LASTEXITCODE" in ALTA
    # sin TTY, la salida del chatbot (con el identificador) va a la variable y no a la consola
    assert "run --rm --no-deps -T bot" in ALTA
