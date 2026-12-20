# aithea-madre

**Despliegues aislados de bots de familia y clientes** sobre el código de Heimdall, en win1 (la «Madre» de los textos antiguos: el servidor de casa con la GTX 1060). Es un **proyecto en paralelo** de la oficina aithea, fuera de la Oficina SaaS.

| Carpeta | Qué hay |
|---|---|
| [`bots/bruno/`](bots/bruno/) | **Hermes**, el bot de hábitos y escritura diaria de un familiar |
| [`plantilla-bot/`](plantilla-bot/) | La plantilla estándar para un bot nuevo, con `verificar_bot.py` (comprobación en solo lectura) |
| [`docs/`](docs/) | Arquitectura, ROADMAP, hardware y software |
| [`tests/`](tests/) | Tests de que cada bot cumple la caja aislada |

- **Calidad:** `python -m pytest -q` (los tests de aislamiento son de pytest) · `gitleaks git .` (o `pre-commit install`).
- **Reglas:** solo Thea fusiona (P84). Los secretos, solo en `C:\oficina\secretos\<bot>.env` de win1. Cada bot tiene su base de datos, su red y su token. Más detalle en [`CLAUDE.md`](CLAUDE.md), [`docs/ROADMAP.md`](docs/ROADMAP.md) y [`CHANGELOG.md`](CHANGELOG.md).
