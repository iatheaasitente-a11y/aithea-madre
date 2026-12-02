# Máquinas

Inventario de los ordenadores de la oficina. Lo que aún no está medido aparece como *pendiente*.

## Resumen

| Alias | Nombre Tailscale | Sistema | Papel | Lo que ya sabemos |
|---|---|---|---|---|
| — | `acer` | Arch Linux | Máquina central: repo `~/aithea`, Claude Code (suscripción, sin clave de API) y tmux `oficina`. **Sin Ollama** | Usuario `varo14f` (`/home/varo14f`). CPU: AMD Ryzen 5 5500U (6 núcleos / 12 hilos). RAM: 7,1 GB. GPU: Radeon integrada |
| `win1` | `desktop-6n2o00q` | Windows | Unido a Tailscale; ahora mismo por relé (~110 ms). SSH con clave desde el Acer **funciona** | Usuario SSH: `alvaro` (grupo Administradores). CPU y RAM *pendientes* |
| `win2` | `desktop-21gtfc0` | Windows | Servidor SSH instalado; Tailscale en «NoState» (pendiente de reiniciar o reinstalar). Clave SSH *pendiente* | Usuario SSH: `alex` (administrador). CPU y RAM *pendientes* |

## Acer (detalle)

- Sistema: **Arch Linux**
- Procesador: **AMD Ryzen 5 5500U** (6 núcleos, 12 hilos)
- Memoria: **7,1 GB** de RAM
- Gráficos: **AMD Radeon integrada** (no hay una tarjeta NVIDIA en este portátil)
- Ollama: **no está instalado** aquí; el Acer se conectará al Ollama del Windows que tenga la GTX 1060, cuando el acceso remoto funcione

## La GPU (GTX 1060)

Uno de los dos Windows tiene una **NVIDIA GeForce GTX 1060 de 6 GB** y es donde corre Ollama.

- Medido el **12 de noviembre de 2026** con `nvidia-smi`: controlador **560.94**, CUDA **12.6**.
- Con 6 GB de memoria de vídeo suele caber **un modelo de unos 4B a la vez**. Ollama puede intercambiar modelos, pero no tener varios grandes cargados a la vez.
- En un inventario anterior, Ollama usaba **Vulkan** porque ese controlador era más antiguo de lo que pedía CUDA para esta tarjeta (se pedía ≥ 570). *Conviene volver a comprobarlo con `nvidia-smi` y `ollama ps`.*
- **Pendiente:** cuál de los dos nombres (`desktop-21gtfc0` / `win2` o `desktop-6n2o00q` / `win1`) es el de la máquina con la GPU.

Los 11 modelos de Ollama están listados en [ollama.md](ollama.md).

## Móviles

`iphone-11` y `redmi-15c` están en la misma cuenta de Tailscale. No corren la oficina; sirven para llegar a la red desde el teléfono.

## Cómo completar lo pendiente

En los Windows (PowerShell): `Get-ComputerInfo`, `nvidia-smi`, `ollama list`. Luego se actualiza este documento en una rama, sin tocar `main`.
