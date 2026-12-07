# Hardware

Tabla de CPU, RAM y GPU de cada ordenador. Medido el **7 de diciembre de 2026** (Europe/Madrid), con `systeminfo` y `wmic` en los Windows. El detalle y el papel de cada uno están en [maquinas.md](maquinas.md).

En `systeminfo` de Windows, el punto de `16.297 MB` es el separador de miles (son 16.297 MB, unos 15,9 GB).

| Nombre | CPU | RAM | GPU |
|---|---|---|---|
| `acer` | AMD Ryzen 5 5500U (6 núcleos / 12 hilos) | 7,1 GB | AMD Radeon integrada |
| `win1` | Intel Core i5-8400 a 2,80 GHz | 15,9 GB (16.297 MB en `systeminfo`) | NVIDIA GeForce GTX 1060 6 GB (controlador 582.78 el 5-12-2026) |
| `win2` | Intel Core i5-3337U a 1,80 GHz (portátil antiguo de bajo consumo) | 11,9 GB (12.174 MB en `systeminfo`) | NVIDIA GeForce GT 720M + Intel HD Graphics 4000 (la GT 720M es demasiado antigua para CUDA de Ollama: solo CPU) |
| `win3` | Intel Core i7-7700K a 4,20 GHz | 32,0 GB (32.722 MB en `systeminfo`) | NVIDIA GeForce GTX 950 (2 GB de VRAM) |

Los tres Windows son **Windows 10** (compilación 19045). El Acer es **Arch Linux**.

## Papeles (Thea puede cambiarlos)

- **acer:** consola (tmux, SSH, Claude Code). Sin Ollama. Hardware del 2-12-2026, sin cambios.
- **win1:** nodo principal de Ollama (GPU, modelos medios como `qwen3:8b` / `llama3.1:8b` si caben en 6 GB). También Heimdall, Vigilante y el Panel.
- **win3:** segundo trabajador y **sede del agente local grande de la oficina** (`qwen3:30b-a3b`, MoE de ~19 GB, con *tool calling*). También puede llevar modelos medios (8B) o un 14B cuantizado, todos por CPU/RAM (más lentos; la GTX 950 solo tiene 2 GB de vídeo). Nada crítico de la oficina depende de que esté encendido: está en otra casa y puede estar apagado.
- **win2:** solo modelos muy pequeños (1B-1,5B) y tareas ligeras.

Notas:

- **Acer** (Arch Linux, consola): sin Ollama. Medido el 2-12-2026.
- **win1** (Windows, servidor): el 12-11-2026 el controlador era 560.94, CUDA 12.6. El 5-12-2026 el controlador era 582.78 y `qwen3:4b` corría al 100 % en la GPU. Con 6 GB de VRAM cabe, en la práctica, un modelo de unos 4B a 8B cuantizado a la vez.
- **win2** (Windows, nodo ligero): 193 GB libres en el disco C (anotado antes). La gráfica dedicada no sirve para CUDA de Ollama; los modelos van por CPU.
- **win3** (Windows, nodo remoto, en otra casa): `qwen3:30b-a3b` cabe en los 32 GB de RAM (el modelo ocupa unos 19 GB; Windows también necesita memoria). Irá por CPU, así que será más lento que win1 en GPU. Puede estar apagado: el respaldo es win1 (y win2 para lo pequeño).
