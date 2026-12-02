# Ollama

Ollama corre en el Windows que tiene la GTX 1060 (aún *pendiente* confirmar el nombre Tailscale de esa máquina). El Acer **no** tiene Ollama: le habla por la red, cuando el acceso remoto funcione.

## Modelos descargados (11)

Lista tomada del inventario de esta máquina:

- `qwen3-vl:2b`
- `gemma3:4b`
- `qwen3:4b-instruct-2507-q4_K_M`
- `moondream`
- `glm-ocr`
- `qwen2.5:1.5b`
- `llama3.2:1b`
- `qwen3.5:4b`
- `phi4-mini`
- `qwen3:4b`
- `llama3.2:3b`

Con 6 GB de VRAM cabe, en la práctica, **un modelo de unos 4B a la vez**. Los más pequeños sirven para tareas cortas; `qwen3-vl`, `moondream` y `glm-ocr` para imagen y OCR. El código difícil sigue en Claude Code, en el Acer.

Para ver la lista real en esa máquina: `ollama list`.

## Acceso remoto desde el Acer (pendiente)

La idea es que Ollama en el Windows escuche en la red y el cortafuegos **solo** deje pasar el puerto desde Tailscale, no desde Internet.

Pasos previstos en el Windows (PowerShell **como administrador**):

```powershell
setx OLLAMA_HOST 0.0.0.0 /M
# Crear una regla de cortafuegos llamada "Ollama Tailscale":
#   TCP puerto 11434, solo desde 100.64.0.0/10
# Luego reiniciar Ollama (cerrar el programa o el servicio y volver a abrirlo)
```

Prueba desde el Acer (cambia el nombre por el de la máquina que tenga la GPU, cuando se sepa):

```bash
curl http://NOMBRE-DE-LA-MAQUINA:11434/api/tags
```

**Última prueba (2 de diciembre de 2026):** la conexión hizo *timeout* hacia los dos Windows. El acceso remoto **aún no está comprobado**. Causas posibles: Ollama no se reinició tras el cambio, la regla de cortafuegos no está activa, o se está preguntando al Windows que no tiene Ollama.

Hasta que esa prueba responda, Ollama se usa en local en la máquina de la GPU.
