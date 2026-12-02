# Máquinas

Inventario de los ordenadores de la oficina. Lo que aún no está medido aparece como *pendiente*.

## Resumen

| Nombre Tailscale | Sistema | Papel | Lo que ya sabemos |
|---|---|---|---|
| `acer` | Linux | Máquina central: repo `~/aithea` y Claude Code (suscripción, sin clave de API). **Sin Ollama** | Usuario de inicio: carpeta `/home/varo14f`. Hardware (CPU, RAM, disco) *pendiente* |
| `desktop-21gtfc0` | Windows | Unido a Tailscale; camino directo al Acer (~2 ms) | CPU y RAM *pendientes*. Usuario SSH *pendiente* |
| `desktop-6n2o00q` | Windows | Unido a Tailscale; ahora mismo por relé (~110 ms) | CPU y RAM *pendientes*. Usuario SSH: `alvaro` |

## La GPU (GTX 1060)

Uno de los dos Windows tiene una **NVIDIA GeForce GTX 1060 de 6 GB** y es donde corre Ollama.

- Medido el **12 de noviembre de 2026** con `nvidia-smi`: controlador **560.94**, CUDA **12.6**.
- Con 6 GB de memoria de vídeo suele caber **un modelo de unos 4B a la vez**. Ollama puede intercambiar modelos, pero no tener varios grandes cargados a la vez.
- En un inventario anterior, Ollama usaba **Vulkan** porque ese controlador era más antiguo de lo que pedía CUDA para esta tarjeta (se pedía ≥ 570). *Conviene volver a comprobarlo con `nvidia-smi` y `ollama ps`.*
- **Pendiente:** cuál de los dos nombres (`desktop-21gtfc0` o `desktop-6n2o00q`) es el de la máquina con la GPU.

Los 11 modelos de Ollama están listados en [ollama.md](ollama.md).

## Móviles

`iphone-11` y `redmi-15c` están en la misma cuenta de Tailscale. No corren la oficina; sirven para llegar a la red desde el teléfono.

## Cómo completar lo pendiente

En Linux (Acer):

```bash
hostnamectl
lscpu | head
free -h
df -h /
```

En Windows (PowerShell): `Get-ComputerInfo`, `nvidia-smi`, `ollama list`. Luego se actualiza este documento en una rama, sin tocar `main`.
