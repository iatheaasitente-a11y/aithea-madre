# aithea-madre

Documentación de la red de casa: los ordenadores, Tailscale, el acceso por SSH y Ollama.

Está escrita para leerla con calma. Si un dato aún no está confirmado, aparece como *pendiente*.

> **Este repo es público.** No se escriben aquí contraseñas, tokens, datos personales ni IPs. Para hablar de un ordenador se usa su **nombre** (`acer`, `win1`, `win2`, `win3`). Las IPs de Tailscale (rango `100.x`) solo sirven dentro de tu red Tailscale, y no se apuntan aquí. Recomendación: **hacer este repositorio privado** (en GitHub: *Settings → General → Danger Zone → Change visibility*).

## Estado (7 de diciembre de 2026)

- **acer** (Arch Linux) es la **consola**: Claude Code, `~/aithea` y la sesión tmux `oficina`. No tiene Ollama. Hardware: Ryzen 5 5500U, 7,1 GB de RAM, gráficos Radeon integrados.
- **win1** (Windows) es el **servidor**: tiene la **GTX 1060 de 6 GB** y **Ollama 0.40.16** (11 modelos). El SSH con clave desde el Acer funciona. Ollama **responde desde el Acer** (`curl http://win1:11434/api/version`). El 5-12, `qwen3:4b` corría al 100 % en la GPU (controlador NVIDIA 582.78). CPU y RAM *pendientes*.
- **win2** (Windows) es un **nodo de trabajo**. Thea indica que tiene RAM de sobra, así que los agentes se pueden repartir entre win1 y win2. El SSH con clave desde el Acer funciona (el 4-12 hubo un corte por timeout; Thea volvió a entrar el 5-12). CPU, RAM exacta y gráfica **aún no están anotadas** (las enseña el comprobador de `aithea`).
- **win3** (Windows) es un **nodo de trabajo remoto** (PC Windows en otra casa), unido por Tailscale, con el mismo papel que win2 (Ollama con modelos pequeños). Hardware **pendiente**. El nombre de Tailscale y el usuario de Windows no se escriben aquí; hay una plantilla SSH en [docs/acceso-ssh.md](docs/acceso-ssh.md).
- Los cuatro están (o estarán, en el caso de win3) en la misma cuenta de Tailscale. También hay dos móviles: `móvil 1` y `móvil 2`.

```mermaid
flowchart LR
  acer["acer\nArch Linux, consola"]
  win1["win1\nWindows, GPU, Ollama"]
  win2["win2\nWindows, nodo de trabajo"]
  win3["win3\nWindows, nodo remoto"]
  tel1["móvil 1"]
  tel2["móvil 2"]
  acer --- win1
  acer --- win2
  acer --- win3
  acer --- tel1
  acer --- tel2
```

El plan de descargas, los scripts de instalación y las fichas de cada agente están en el repo privado [aithea](https://github.com/iatheaasitente-a11y/aithea), rama `grok/plan-descargas` (`docs/trabajo/plan-descargas.md` e `infra/maquinas/README.md`).

## Documentos

| Documento | Qué cuenta |
|---|---|
| [docs/red-tailscale.md](docs/red-tailscale.md) | La red Tailscale y los nodos |
| [docs/maquinas.md](docs/maquinas.md) | Cada ordenador y la GPU |
| [docs/hardware.md](docs/hardware.md) | Tabla de CPU, RAM y GPU (lo no medido aparece como *pendiente*) |
| [docs/acceso-ssh.md](docs/acceso-ssh.md) | Cómo entrar por SSH desde el Acer |
| [docs/ollama.md](docs/ollama.md) | Modelos y acceso remoto a Ollama |
| [docs/pendientes.md](docs/pendientes.md) | Lo que falta por comprobar o terminar |
| [docs/software.md](docs/software.md) | Resumen de software; el detalle está en los documentos de arriba |

## Historial

- **2026-12-07.** Se apunta **win3**: PC Windows remoto (en otra casa), nodo trabajador de Ollama, conectado por Tailscale; hardware pendiente. Se añade la tabla de hardware y la plantilla SSH del Acer para `Host win3` (solo placeholders).
- **2026-12-05.** Se actualiza el estado real: win1 es la máquina de la GPU y de Ollama; Ollama responde desde el Acer; SSH con clave a win1 y a win2; win2 está en la red (ya no está en «NoState») y pasa a ser nodo de trabajo. Se dejan de usar nombres de equipo de Windows; en todo el repo se habla solo de `acer`, `win1` y `win2`. El relé de Tailscale de win1 no se ha vuelto a medir.
- **2026-12-02 (noche).** Se apuntó el hardware del Acer. El SSH con clave a win1 funcionaba desde el Acer. win2 tenía el servidor SSH, pero Tailscale estaba en «NoState» y la clave aún no estaba copiada. El acceso remoto a Ollama no se pudo comprobar ese día.
- **2026-12-02.** Los tres ordenadores y los dos móviles quedaron en la misma cuenta de Tailscale. En los dos Windows se instaló el servidor OpenSSH y una regla de cortafuegos que solo admite SSH desde la red Tailscale. En el Acer se empezó una sesión `tmux` llamada `oficina` y los alias SSH `win1` / `win2`.
