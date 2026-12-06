# Ollama

Ollama corre en **win1** (GTX 1060 de 6 GB). El Acer **no** tiene Ollama: le habla por la red. En **win2** y en **win3** Ollama es opcional y solo para modelos pequeños, si Thea lo pide.

## Estado (7 de diciembre de 2026)

- Versión en win1: **0.40.16**.
- Desde el Acer, Ollama **responde**: `curl http://win1:11434/api/version` y `curl http://win1:11434/api/tags`.
- `qwen3:4b` corría al 100 % en la GPU (controlador NVIDIA 582.78).
- **win3** aún no tiene Ollama instalado (el script está en `aithea`, `infra/maquinas/win3/`).

## Modelos descargados (11)

Lista tomada del inventario de win1 (12-11-2026; el 5-12 seguían estos 11):

- `qwen3-vl:2b` (1,9 GB)
- `gemma3:4b` (3,4 GB)
- `qwen3:4b-instruct-2507-q4_K_M` (2,5 GB)
- `moondream` (1,7 GB)
- `glm-ocr` (2,7 GB)
- `qwen2.5:1.5b` (986 MB)
- `llama3.2:1b` (1,3 GB)
- `qwen3.5:4b` (3,3 GB)
- `phi4-mini` (2,5 GB)
- `qwen3:4b` (2,5 GB) — el de Heimdall
- `llama3.2:3b` (2,0 GB)

Con 6 GB de VRAM cabe, en la práctica, **un modelo de unos 4B a la vez**. Los más pequeños sirven para tareas cortas; `qwen3-vl`, `moondream` y `glm-ocr` para imagen y OCR. El código difícil sigue en Claude Code, en el Acer.

Pendientes de bajar (plan de `aithea`, no se instalan solos): `nomic-embed-text` (274 MB) y `qwen2.5-coder:3b` (1,9 GB).

Para ver la lista real en win1: `ollama list`. Desde el Acer: `curl http://win1:11434/api/tags`.

## Incidencia al bajar modelos (noche del 6 de diciembre de 2026)

En win1 y en win2, `ollama pull` falló al descargar los blobs desde `*.r2.cloudflarestorage.com` con `tls: failed to verify certificate: x509: certificate signed by unknown authority`. El manifiesto sí se descargaba. La causa más probable es de red (no está confirmada). Solución: repetir el instalador más tarde o desde otra red; el script es idempotente y sigue donde se quedó.

## Acceso remoto desde el Acer

La idea es que Ollama en win1 escuche en la red y el cortafuegos **solo** deje pasar el puerto desde Tailscale, no desde Internet.

En win1 (PowerShell **como administrador**), si hubiera que volver a dejarlo:

```powershell
setx OLLAMA_HOST 0.0.0.0 /M
# Crear una regla de cortafuegos llamada "Ollama Tailscale":
#   TCP puerto 11434, solo desde la red Tailscale (rango 100.64.0.0/10)
# Luego reiniciar Ollama (cerrar el programa o el servicio y volver a abrirlo)
```

Prueba desde el Acer:

```bash
curl http://win1:11434/api/tags
```

**Última prueba (5 de diciembre de 2026):** Ollama de win1 **responde** desde el Acer. El 2 de diciembre la conexión había hecho *timeout*; ese día el acceso remoto aún no estaba comprobado.

Heimdall, cuando se instale en win1, debe usar `http://localhost:11434` (no admite el nombre `win1` en `HEIMDALL_OLLAMA_URL`).
