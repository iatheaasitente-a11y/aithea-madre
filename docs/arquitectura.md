# Arquitectura · aithea-madre

```
win1 (Docker)
 ├─ proyecto compose «win1» (aithea)        → oficina, heimdall de Thea, voz (red interna aithea_voz)
 └─ proyecto compose «hermes-bruno» (aquí)  → hermes-bruno
        imagen heimdall:local (la misma de Heimdall, sin construir aquí)
        volumen hermes_bruno_datos · red hermes_bruno_red · C:\oficina\secretos\bruno.env
        sale solo a Telegram y a Ollama (win3 qwen3:30b, respaldo win1 qwen3:8b); ninguna red de la oficina
```

## Decisiones
- **Un proyecto compose por bot**, con un nombre fijo (`-p <bot>`): así nadie puede pisar el contenedor ni el volumen de otro.
- **La imagen se comparte y los datos no:** un arreglo de Heimdall llega a todos los bots al reconstruir `heimdall:local`, pero cada uno conserva su SQLite.
- **Sin puertos:** el bot hace *long polling* a Telegram y no necesita que nadie entre.
- **Sin voz por ahora:** Hermes no se une a ninguna red de la oficina (tampoco `aithea_voz`). El anexo de voz (aithea-madre#2) queda en borrador y **no se activa** (orden P101): `tests/test_bots.py` falla si un compose de bot nombra esa red.
