# aithea-madre

Documentación de la red de casa: los ordenadores, Tailscale, el acceso por SSH y Ollama.

Está escrita para leerla con calma. Si un dato aún no está confirmado, aparece como *pendiente*.

> **Este repo es público.** No se escriben aquí contraseñas, tokens ni IPs completas. Para hablar de un ordenador se usa su **nombre de Tailscale** (por ejemplo `acer`). Las IPs de Tailscale (rango `100.x`) solo sirven dentro de tu red Tailscale, pero por precaución no las apuntamos aquí. Recomendación: **hacer este repositorio privado** (en GitHub: *Settings → General → Danger Zone → Change visibility*).

## Cómo está montado

- **acer** (Arch Linux) es la máquina central. Usuario `varo14f`. Ahí corre Claude Code, en `~/aithea`, y la sesión tmux `oficina`. No tiene Ollama. Hardware: Ryzen 5 5500U, 7,1 GB de RAM, gráficos Radeon integrados.
- **win1** es el Windows `desktop-6n2o00q`, usuario `alvaro`. El SSH con clave desde el Acer **ya funciona** (sin contraseña). Ahora mismo llega por un relé de Tailscale en Madrid, unos 110 ms.
- **win2** es el Windows `desktop-21gtfc0`, usuario `alex`. El servidor SSH está instalado, pero Tailscale está parado en «NoState» (hace falta reiniciar o reinstalar) y aún no tiene la clave del Acer.
- Uno de los dos Windows tiene una **GTX 1060 de 6 GB** y Ollama, con 11 modelos. *Aún no está confirmado cuál de los dos es.*
- También hay dos móviles en la misma cuenta de Tailscale: `iphone-11` y `redmi-15c`.

```mermaid
flowchart LR
  acer["acer\nArch Linux, jefe"]
  win1["win1 = desktop-6n2o00q\nWindows, SSH OK, relé ~110 ms"]
  win2["win2 = desktop-21gtfc0\nWindows, Tailscale NoState"]
  tel1["iphone-11"]
  tel2["redmi-15c"]
  acer --- win1
  acer -. "relé DERP Madrid" .-> win1
  acer -. "pendiente" .-> win2
  acer --- tel1
  acer --- tel2
```

## Documentos

| Documento | Qué cuenta |
|---|---|
| [docs/red-tailscale.md](docs/red-tailscale.md) | La red Tailscale, los nodos y qué hacer si aparece «NoState» |
| [docs/maquinas.md](docs/maquinas.md) | Cada ordenador y la GPU |
| [docs/acceso-ssh.md](docs/acceso-ssh.md) | Cómo entrar por SSH desde el Acer |
| [docs/ollama.md](docs/ollama.md) | Modelos y acceso remoto a Ollama |
| [docs/pendientes.md](docs/pendientes.md) | Lo que falta por comprobar o terminar |
| [docs/hardware.md](docs/hardware.md) / [docs/software.md](docs/software.md) | Resúmenes cortos; el detalle está en los documentos de arriba |

El plan de la oficina de agentes (tareas, Claude Code, monorepo `aithea`) vive en el repo privado [aithea](https://github.com/iatheaasitente-a11y/aithea), no aquí.

## Historial

- **2026-12-02 (noche).** Se apuntó el hardware del Acer. El SSH con clave a **win1** (`desktop-6n2o00q`, usuario `alvaro`) funciona desde el Acer, sin contraseña. **win2** (`desktop-21gtfc0`, usuario `alex`) tiene el servidor SSH, pero Tailscale está en «NoState» y la clave aún no está copiada (pendiente de reiniciar o reinstalar Tailscale). El acceso remoto a Ollama sigue sin comprobar.
- **2026-12-02.** Los tres ordenadores y los dos móviles quedaron en la misma cuenta de Tailscale. En los dos Windows se instaló el servidor OpenSSH y una regla de cortafuegos que solo admite SSH desde la red Tailscale. Se dejó preparado (aún sin éxito en la prueba) el acceso remoto a Ollama. En el Acer se empezó una sesión `tmux` llamada `oficina` y los alias SSH `win1` / `win2`.
