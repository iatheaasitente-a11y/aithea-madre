# Máquinas

Inventario de los ordenadores de la oficina. Lo que aún no está medido aparece como *pendiente*. En este repo solo se usan los nombres `acer`, `win1` y `win2` (sin IPs ni nombres de equipo de Windows).

## Resumen

| Nombre | Sistema | Papel | Lo que ya sabemos |
|---|---|---|---|
| `acer` | Arch Linux | Consola: repo `~/aithea`, Claude Code (suscripción, sin clave de API) y tmux `oficina`. **Sin Ollama** | CPU: AMD Ryzen 5 5500U (6 núcleos / 12 hilos). RAM: 7,1 GB. GPU: Radeon integrada |
| `win1` | Windows | **Servidor.** GTX 1060 de 6 GB y Ollama. SSH con clave desde el Acer **funciona**. Ollama **responde** desde el Acer | GPU y driver confirmados el 5-12-2026 (ver abajo). CPU y RAM *pendientes* |
| `win2` | Windows | **Nodo de trabajo** (RAM de sobra, según Thea; los agentes se pueden repartir con win1). SSH con clave desde el Acer **funciona** (corte el 4-12, reanudado el 5-12) | 193 GB libres en el disco C. CPU, RAM exacta y gráfica *pendientes* (los enseña el comprobador de `aithea`) |

## Acer (detalle)

- Sistema: **Arch Linux**
- Procesador: **AMD Ryzen 5 5500U** (6 núcleos, 12 hilos)
- Memoria: **7,1 GB** de RAM
- Gráficos: **AMD Radeon integrada** (no hay una tarjeta NVIDIA en este portátil)
- Ollama: **no está instalado** aquí; el Acer habla con el de win1

## win1 y la GPU (GTX 1060)

**win1** es el Windows con la **NVIDIA GeForce GTX 1060 de 6 GB** y donde corre Ollama.

- Medido el **12 de noviembre de 2026** con `nvidia-smi`: controlador **560.94**, CUDA **12.6**.
- El **5 de diciembre de 2026**: controlador **582.78**. `qwen3:4b` corría al **100 % en la GPU**.
- Con 6 GB de memoria de vídeo suele caber **un modelo de unos 4B a la vez**. Ollama puede intercambiar modelos, pero no tener varios grandes cargados a la vez.

Los 11 modelos de Ollama están listados en [ollama.md](ollama.md).

## win2

Nodo de trabajo. Thea indica que tiene RAM de sobra; los números exactos de procesador, memoria y gráfica **aún no están anotados**. El comprobador de solo lectura del repo `aithea` (`infra/descargas/comprobar.ps1 -Maquina win2`) los enseña, sin números de serie ni IPs.

## Móviles

`iphone-11` y `redmi-15c` están en la misma cuenta de Tailscale. No corren la oficina; sirven para llegar a la red desde el teléfono.

## Cómo completar lo pendiente

En los Windows, el comprobador de `aithea` (`comprobar.ps1`) enseña RAM, procesador y gráfica. Luego se actualiza este documento en una rama, sin tocar `main`.
