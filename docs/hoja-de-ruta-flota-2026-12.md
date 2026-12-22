# Hoja de ruta · Flota de Bots Aislados (diciembre 2026)

> Plan de arquitectura, alta personalizada, privacidad y observabilidad técnica para `iatheaasitente-a11y/aithea-madre` (verificado al 22 dic 2026).
> Índice maestro y estado vivo del ecosistema: `aithea/docs/wiki/INDICE.md` y `aithea/docs/wiki/ESTADO.md`.
> **Regla de fusión:** todas las PRs de `aithea-madre` entran en borrador y **solo Thea** las revisa y fusiona.

---

## 1. Arquitectura recomendada: bots individuales vs multi-usuario

| Criterio | Bots individuales (modelo actual `aithea-madre`) | Bot único multi-usuario (filtrado por ID) |
|---|---|---|
| **Aislamiento y privacidad** | **100 % real:** 1 contenedor + 1 SQLite + 1 red Docker + 1 token por persona. Imposible cruzar datos por un error de consulta. | Depende de filtrar correctamente cada query por `user_id`; un fallo puede mezclar datos. |
| **Identidad en Telegram** | Cada persona tiene su propio `@username`, nombre visible y foto de perfil en Telegram. | Mismo `@username`, nombre y foto para todos (solo cambia cómo se presenta dentro del texto). |
| **Disponibilidad** | Si una instancia falla o se actualiza, las demás siguen operativas. | Una caída o reinicio afecta a todos los usuarios a la vez. |
| **Consumo en `win1`** | Ligero: todos comparten la misma imagen `heimdall:local` y el mismo contenedor de voz (`http://voz:8770`). | Mínimo consumo al escalar a decenas o cientos de usuarios. |

### Decisión de arquitectura
- **Hasta ~15 personas (familia, amigos y primeros clientes):** mantener **bots individuales aislados** en `aithea-madre`.
- **Escalado futuro SaaS (decenas o cientos de clientes):** evaluar instancia multi-usuario o VM dedicada por cliente con contrato de datos, retención y borrado documentados antes del primer despliegue.

---

## 2. Personalización inicial desde `alta.ps1`

Al dar de alta un nuevo bot `<slug>` (en minúsculas, sin datos personales en el nombre del servicio), el flujo de `alta.ps1` se ampliará para inicializar las preferencias base de forma guiada sin tocar secretos ajenos:

1. **Identidad del bot:** nombre con el que se presenta (`bot_name`) y tono por defecto (`tone`), guardados en `usuarios.preferencias_json` de su propia SQLite (nunca en el repo).
2. **Voz compartida opcional:** activación de `voice_enabled` y selección de `voice_id` de Piper TTS (conectado a la red interna `voz` de `http://voz:8770`, sin duplicar el contenedor de voz).
3. **Check-ins proactivos:** configuración inicial de `checkin_morning` y `checkin_night` (con `checkins_enabled`) modificables después por el usuario desde `/menu -> Ajustes`.
4. **Verificación automática:** ejecutar `python plantilla-bot/verificar_bot.py` y `python -m pytest -q` para validar caja endurecida (`read_only`, `cap_drop: ALL`, `no-new-privileges`, sin puertos expuestos y límites de CPU/RAM/pids).

---

## 3. Checklist obligatorio de privacidad y aislamiento

Antes de desplegar o actualizar cualquier bot de la flota se deben cumplir todos los puntos:

- [ ] **Cero PII en GitHub:** ni nombres reales de personas, ni teléfonos, ni correos, ni IDs numéricos de Telegram en repos, commits, issues, PRs ni logs.
- [ ] **Secretos fuera del repo:** solo en `C:\oficina\secretos\<bot>.env` en `win1` (copiado desde `plantilla-bot/bot.env.example`), con `gitleaks` en verde.
- [ ] **Aislamiento de red y datos:** volumen SQLite propio (`<bot>_datos`), red Docker propia y sin puertos publicados hacia el exterior.
- [ ] **Bloqueo en `oficina-mcp`:** `HEIMDALL_HERRAMIENTAS_OFICINA=0` por defecto; Hermes y bots familiares permanecen en `SIN_ACCESO` en `aithea/core/mcp/oficina_mcp.py`.
- [ ] **Token único de BotFather:** nunca reutilizar un token entre dos instancias (evita conflictos `409 Conflict`).
- [ ] **Copia de seguridad incluida:** el volumen `<bot>_datos` entra en la copia programada de `win1` (y cifrada cuando sea para clientes).

---

## 4. Integración con observabilidad privada (`metricas-bot.json`)

Para que la oficina y Thea detecten degradaciones de chat antes que el usuario final sin leer jamás sus conversaciones:

- Cada instancia monta un fichero/carpeta de estado técnico mínimo (`/app/estado/metricas-bot.json`, solo escritura para el bot y solo lectura para el colector de `win1`).
- El colector de la oficina lee exclusivamente contadores numéricos (`mensaje_degradado`, `sin_sintesis`, `timeouts_ollama`, `fallbacks_win3_a_win1`, `errores_herramienta`, `latencia_ms_p95`, `voz_errores`, `estado_chat`) identificados únicamente por el alias del servicio.
- Los tests de aislamiento en `tests/` comprobarán que ninguna clave de `metricas-bot.json` pueda transportar texto libre de mensajes ni datos personales.

---

## 5. Próximos pasos en `aithea-madre`

1. **Fase 1:** completar fusión de `#7` (`alta.ps1` + checklist de 7 puntos) cuando Thea dé luz verde.
2. **Fase 2:** añadir montaje de `metricas-bot.json` (solo contadores técnicos, 0 PII) en `plantilla-bot/docker-compose.yml` y su validación en `verificar_bot.py` + `tests/`.
3. **Fase 3:** extender `alta.ps1` para fijar nombre del bot, tono, voz Piper y horarios iniciales de check-in al crear una nueva instancia.
