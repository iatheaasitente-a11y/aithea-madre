# Máquinas

Inventario de los ordenadores de la oficina. En este repo solo se usan los nombres `acer`, `win1`, `win2` y `win3` (sin IPs ni nombres de equipo de Windows). Hardware medido el **7 de diciembre de 2026** (Europe/Madrid). Thea puede cambiar los papeles.

## Resumen

| Nombre | Sistema | Papel | Lo que ya sabemos |
|---|---|---|---|
| `acer` | Arch Linux | Consola: repo `~/aithea`, Claude Code (suscripción, sin clave de API) y tmux `oficina`. **Sin Ollama** | CPU: AMD Ryzen 5 5500U (6 núcleos / 12 hilos). RAM: 7,1 GB. GPU: Radeon integrada. Medido el 2-12-2026 |
| `win1` | Windows 10 (19045) | **Servidor y nodo principal de Ollama.** GTX 1060 de 6 GB. Heimdall, Vigilante y Panel. SSH con clave desde el Acer **funciona**. Ollama **responde** desde el Acer | Intel Core i5-8400 a 2,80 GHz. 15,9 GB de RAM. GTX 1060 6 GB (controlador 582.78 el 5-12-2026) |
| `win2` | Windows 10 (19045) | **Nodo ligero:** solo modelos muy pequeños (1B-1,5B) y tareas ligeras. SSH con clave desde el Acer **funciona** (corte el 4-12, reanudado el 5-12) | Intel Core i5-3337U a 1,80 GHz. 11,9 GB de RAM. GT 720M + Intel HD 4000 (sin CUDA de Ollama: solo CPU). 193 GB libres en el disco C |
| `win3` | Windows 10 (19045) | **Segundo trabajador y sede del agente local grande** (`qwen3:30b-a3b`). PC remoto (otra casa), unido por Tailscale. Nada crítico: puede estar apagado. SSH desde el Acer **funciona** (aún con contraseña; falta la clave) | Intel Core i7-7700K a 4,20 GHz. 32,0 GB de RAM. GTX 950 (2 GB de VRAM): los modelos grandes van por CPU/RAM |

La tabla corta de CPU, RAM y GPU está en [hardware.md](hardware.md). Los papeles, también.

## Acer (detalle)

- Sistema: **Arch Linux**
- Procesador: **AMD Ryzen 5 5500U** (6 núcleos, 12 hilos)
- Memoria: **7,1 GB** de RAM
- Gráficos: **AMD Radeon integrada** (no hay una tarjeta NVIDIA en este portátil)
- Ollama: **no está instalado** aquí; el Acer habla con el de win1 (y, cuando estén, con win2 y win3)

## win1 (nodo principal de Ollama, GPU)

**win1** es el Windows con la **NVIDIA GeForce GTX 1060 de 6 GB**, donde corre el Ollama principal, y donde se instalan Heimdall, el Vigilante y el Panel.

- Procesador: **Intel Core i5-8400** a 2,80 GHz.
- Memoria: **15,9 GB** de RAM (16.297 MB en `systeminfo`).
- Sistema: **Windows 10**, compilación 19045.
- Medido el **12 de noviembre de 2026** con `nvidia-smi`: controlador **560.94**, CUDA **12.6**.
- El **5 de diciembre de 2026**: controlador **582.78**. `qwen3:4b` corría al **100 % en la GPU**.
- Con 6 GB de memoria de vídeo suele caber **un modelo de unos 4B a 8B cuantizado a la vez** (por ejemplo `llama3.1:8b`). Ollama puede intercambiar modelos, pero no tener varios grandes cargados a la vez.

Los modelos de Ollama de win1 están listados en [ollama.md](ollama.md).

## win2 (solo modelos pequeños)

Nodo ligero: procesador de portátil antiguo (**Intel Core i5-3337U** a 1,80 GHz), **11,9 GB** de RAM y gráficas **NVIDIA GeForce GT 720M** e **Intel HD Graphics 4000**. La GT 720M es demasiado antigua para CUDA de Ollama, así que los modelos van **solo por CPU**. Por eso aquí solo se bajan modelos muy pequeños (1B-1,5B) y se le dejan tareas ligeras.

## win3 (agente local grande, remoto)

PC Windows remoto (en otra casa), unido por Tailscale. Es el segundo trabajador de Ollama y **donde vive el agente local grande de la oficina**: `qwen3:30b-a3b` (MoE, unos 19 GB, con *tool calling*). También puede llevar modelos medios (`qwen3:8b`, `llama3.1:8b`) o un 14B cuantizado.

- Procesador: **Intel Core i7-7700K** a 4,20 GHz (el más potente de los tres Windows).
- Memoria: **32,0 GB** de RAM (32.722 MB en `systeminfo`): bastante para cargar `qwen3:30b-a3b`.
- Gráfica: **NVIDIA GeForce GTX 950** (2 GB de VRAM). No cabe el modelo grande en el vídeo, así que irá por CPU/RAM y será más lento que win1 en la GTX 1060.
- Nada crítico de la oficina debe depender solo de win3: puede estar apagado. Si no contesta, se usa win1 (y win2 para lo pequeño).

El instalador está en el repo `aithea` (`infra/maquinas/win3/instalar.ps1`, con `-TodoNodo`). El nombre de Tailscale y el usuario de Windows van en la plantilla SSH del Acer, no se apuntan aquí.

## Móviles

`móvil 1` y `móvil 2` están en la misma cuenta de Tailscale. No corren la oficina; sirven para llegar a la red desde el teléfono.

## Cómo actualizar este inventario

En los Windows, el comprobador de `aithea` (`comprobar.ps1`) enseña RAM, procesador y gráfica. Los cambios se hacen en una rama, sin tocar `main`.
