# Arquitectura · aithea-madre

```
win1 (Docker)
 ├─ proyecto compose «win1» (aithea)        → oficina, heimdall de Thea, voz (red interna aithea_voz)
 └─ proyecto compose «hermes-bruno» (aquí)  → hermes-bruno
        imagen heimdall:local (la misma de Heimdall, sin construir aquí)
        volumen hermes_bruno_datos · red hermes_bruno_red · C:\oficina\secretos\bruno.env
        sale solo a Telegram y al Ollama del propio win1 (y a la voz, si se une a aithea_voz)
```

## Decisiones
- **Un proyecto compose por bot**, con un nombre fijo (`-p <bot>`): así nadie puede pisar el contenedor ni el volumen de otro.
- **La imagen se comparte y los datos no:** un arreglo de Heimdall llega a todos los bots al reconstruir `heimdall:local`, pero cada uno conserva su SQLite.
- **Sin puertos:** el bot hace *long polling* a Telegram y no necesita que nadie entre.
- **La voz es opcional:** con el anexo `docker-compose.voz.yml`, que une el bot a la red interna `aithea_voz`, sin salida a internet.
