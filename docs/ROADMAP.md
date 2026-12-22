# ROADMAP · aithea-madre

## Hecho
- Hermes, el bot familiar: aislado y en marcha en win1 (20-12, con su chat permitido corregido).

## Ahora (P98)
- Estándar profesional y **plantilla estándar de despliegue aislado** (abajo).
- La voz para Hermes (#2, en borrador).

## Plantilla estándar de despliegue aislado (bots de familia y clientes)
Para un bot nuevo `<bot>` (en minúsculas, sin espacios):
1. **Token nuevo** de @BotFather. Nunca se reutiliza otro: dos bots con el mismo token chocan con un 409.
2. **Secretos:**
   - se crea `C:\oficina\secretos\<bot>.env` en win1, copiando `plantilla-bot/bot.env.example`;
   - se rellenan `TELEGRAM_BOT_TOKEN` y `TELEGRAM_CHAT_ID`;
   - el fichero nunca se sube.
3. **Compose:** se usa `plantilla-bot/` con `BOT_SLUG=<bot>` (contenedor, volumen y red salen de ese nombre); `python plantilla-bot/verificar_bot.py` lo comprueba en solo lectura.
4. **Tests:** `python -m pytest -q` comprueba la caja:
   - `read_only`, `cap_drop` y `no-new-privileges`;
   - usuario sin privilegios y sin puertos;
   - límites de memoria, CPU y pids;
   - secretos fuera del repo;
   - red y volumen propios.
5. **PR en borrador** con el «Informe para Thea». Thea la revisa y la fusiona.
6. **Despliegue** (Thea, o un agente con su sí):
   - `docker compose -p <bot> up -d`;
   - después comprobar `healthy`, el `getMe` de Telegram y que no hay errores en el log.
7. **Copias:** el volumen `<bot>_datos` entra en la copia nocturna de win1. Para los clientes, la copia se exporta cifrada.

### Para clientes (más adelante)
- Una máquina o VM por cliente, si sus datos no pueden convivir con los de la familia.
- Un modelo de Ollama por cliente, o uno compartido con el contexto separado.
- Contrato de datos, retención y borrado documentados antes del primer despliegue.

## Ideas
- Un script `nuevo-bot.ps1` que haga los pasos 2 a 4 sin tocar secretos ajenos.

## Documentación ampliada
- [hoja-de-ruta-flota-2026-12.md](hoja-de-ruta-flota-2026-12.md) — Arquitectura de bots individuales vs escalado futuro, personalización desde `alta.ps1`, checklist de privacidad (0 PII) e integración con `metricas-bot.json` (dic 2026).
