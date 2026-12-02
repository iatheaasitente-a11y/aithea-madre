# aithea-madre

Documentación de la red de casa: los ordenadores, Tailscale, el acceso por SSH y Ollama.

Está escrita para leerla con calma. Si un dato aún no está confirmado, aparece como *pendiente*.

> **Este repo es público.** No se escriben aquí contraseñas, tokens ni IPs completas. Para hablar de un ordenador se usa su **nombre de Tailscale** (por ejemplo `acer`). Las IPs de Tailscale (rango `100.x`) solo sirven dentro de tu red Tailscale, pero por precaución no las apuntamos aquí. Recomendación: **hacer este repositorio privado** (en GitHub: *Settings → General → Danger Zone → Change visibility*).

## Cómo está montado

- **acer** (Linux) es la máquina central. Ahí corre Claude Code, en la carpeta `~/aithea`. No tiene Ollama.
- Hay **dos Windows** en Tailscale: `desktop-21gtfc0` (llega por la red de casa, unos 2 ms) y `desktop-6n2o00q` (ahora mismo pasa por un relé de Tailscale en Madrid, unos 110 ms).
- Uno de esos Windows tiene una **GTX 1060 de 6 GB** y Ollama, con 11 modelos. *Aún no está confirmado cuál de los dos es.*
- También hay dos móviles en la misma cuenta de Tailscale: `iphone-11` y `redmi-15c`.

```mermaid
flowchart LR
  acer["acer\nLinux, jefe"]
  lan["desktop-21gtfc0\nWindows, LAN ~2 ms"]
  rele["desktop-6n2o00q\nWindows, relé ~110 ms"]
  tel1["iphone-11"]
  tel2["redmi-15c"]
  acer --- lan
  acer -. "relé DERP Madrid" .-> rele
  acer --- tel1
  acer --- tel2
```

## Documentos

| Documento | Qué cuenta |
|---|---|
| [docs/red-tailscale.md](docs/red-tailscale.md) | La red Tailscale y los nodos |
| [docs/maquinas.md](docs/maquinas.md) | Cada ordenador y la GPU |
| [docs/acceso-ssh.md](docs/acceso-ssh.md) | Cómo entrar por SSH desde el Acer |
| [docs/ollama.md](docs/ollama.md) | Modelos y acceso remoto a Ollama |
| [docs/pendientes.md](docs/pendientes.md) | Lo que falta por comprobar o terminar |
| [docs/hardware.md](docs/hardware.md) / [docs/software.md](docs/software.md) | Resúmenes cortos; el detalle está en los documentos de arriba |

El plan de la oficina de agentes (tareas, Claude Code, monorepo `aithea`) vive en el repo privado [aithea](https://github.com/iatheaasitente-a11y/aithea), no aquí.

## Historial

- **2026-12-02.** Los tres ordenadores y los dos móviles quedaron en la misma cuenta de Tailscale. En los dos Windows se instaló el servidor OpenSSH y una regla de cortafuegos que solo admite SSH desde la red Tailscale. Se dejó preparado (aún sin éxito en la prueba) el acceso remoto a Ollama. En el Acer se empezó una sesión `tmux` llamada `oficina` y los alias SSH `win1` / `win2`.
