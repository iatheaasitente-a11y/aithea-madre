# Acceso SSH

Desde el Acer se puede abrir una terminal en cada Windows a través de Tailscale, por SSH. El puerto 22 solo se acepta desde la red Tailscale, no desde Internet.

## Qué hay instalado (2 de diciembre de 2026)

En **los dos Windows**:

1. Servidor OpenSSH, con:
   ```powershell
   Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
   ```
2. El servicio `sshd` arranca solo (inicio automático).
3. Regla de cortafuegos llamada **SSH Tailscale**: tráfico **TCP puerto 22**, solo desde el rango de Tailscale `100.64.0.0/10`.

## Usuarios

| Máquina | Usuario SSH |
|---|---|
| `desktop-6n2o00q` | `alvaro` |
| `desktop-21gtfc0` | *pendiente* |

La contraseña o la clave SSH **no se escriben en este repo**. Se quedan en el ordenador (por ejemplo en `~/.ssh/` del Acer).

## Desde el Acer

Se están creando (Claude Code lo está dejando listo) unos alias en `~/.ssh/config`:

- `win1` y `win2` — apuntan a los dos Windows por su nombre de Tailscale.

Cuando existan, el uso es:

```bash
ssh win1
ssh win2
```

Hasta entonces se puede usar el nombre de Tailscale y el usuario, por ejemplo:

```bash
ssh alvaro@desktop-6n2o00q
```

## Sesión tmux «oficina»

En el Acer se usa **tmux** (varias terminales en una ventana) con una sesión llamada `oficina` y **tres paneles**: a la izquierda el Acer; a la derecha, SSH a cada Windows.

El arranque previsto es el script `~/oficina.sh`, que abre esa sesión. El script y la configuración SSH los está creando Claude Code en el Acer; si aún no están, se pueden crear a mano y documentar aquí el resultado.

Para volver a una sesión que ya estaba abierta:

```bash
tmux attach -t oficina
```
