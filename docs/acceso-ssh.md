# Acceso SSH

Desde el Acer se puede abrir una terminal en cada Windows a través de Tailscale, por SSH. El puerto 22 solo se acepta desde la red Tailscale, no desde Internet.

## Estado actual (2 de diciembre de 2026, noche)

| Alias | Máquina | Usuario | SSH desde el Acer |
|---|---|---|---|
| `win1` | `desktop-6n2o00q` | `alvaro` (Administradores) | **Funciona con clave**, sin pedir contraseña |
| `win2` | `desktop-21gtfc0` | `alex` (administrador) | Servidor instalado, pero **aún no tiene la clave** del Acer (el fichero de claves solo tiene líneas de ejemplo). Además Tailscale en win2 está en «NoState»: hay que reiniciar o reinstalarlo antes de copiar la clave por la red |

También se vio que **win2 no alcanzaba el puerto 22 de win1** (la conexión hizo timeout). El camino que sí funciona hoy es **Acer → win1**.

## Qué hay instalado en los dos Windows

1. Servidor OpenSSH, con:
   ```powershell
   Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
   ```
2. El servicio `sshd` arranca solo (inicio automático).
3. Regla de cortafuegos llamada **SSH Tailscale**: tráfico **TCP puerto 22**, solo desde el rango de Tailscale `100.64.0.0/10`.

## Claves (no contraseñas en este repo)

En Windows, si el usuario es administrador, OpenSSH no usa `C:\Users\...\ .ssh\authorized_keys`, sino este fichero:

```
C:\ProgramData\ssh\administrators_authorized_keys
```

En **win1** ese fichero ya tiene la clave pública del Acer. Los permisos se dejaron solo para **Administradores** y **SYSTEM** (con `icacls`). Si otros usuarios pueden leer o escribir ese fichero, OpenSSH ignora las claves.

En **win2** ese fichero todavía tiene solo líneas de ejemplo (no hay una clave real). Copiarla está *pendiente*.

La clave privada se queda en el Acer (`~/.ssh/`), nunca en este repositorio.

### Cómo se copió la clave a win1, y el plan para win2

En el Acer hay un script de ayuda, `~/copiar-clave.sh` (lo escribió Claude Code). Hace esto: se conecta con `ssh -t`, hace una copia de seguridad del fichero de claves (extensión `.bak`), escribe la clave, ajusta los permisos (`icacls`) y reinicia `sshd`.

Para **win2**, cuando Tailscale vuelva a funcionar, el plan es:

1. En el Acer, servir solo la clave **pública** un momento, por Tailscale:
   ```bash
   python -m http.server 8000
   ```
2. En win2, descargarla con `Invoke-WebRequest` y ponerla en `administrators_authorized_keys`, con los mismos permisos que en win1.

Ese plan necesita que Tailscale en win2 esté bien (después del reinicio o de reinstalarlo). Ver [red-tailscale.md](red-tailscale.md).

### Contraseña temporal (cambiarla)

En los dos Windows se puso una **contraseña local débil y temporal**, solo para poder copiar la clave la primera vez. **No se escribe aquí.**

Cuando el acceso con clave funcione en las dos máquinas:

1. Cambia esa contraseña por una **fuerte**.
2. En `C:\ProgramData\ssh\sshd_config` pon `PasswordAuthentication no` y reinicia `sshd`, para que ya no se pueda entrar con contraseña.

## Desde el Acer

El alias `win1` ya está en `~/.ssh/config` y apunta a `desktop-6n2o00q`. El de `win2` se está dejando listo para cuando esa máquina esté alcanzable:

```bash
ssh win1
ssh win2
```

### Aviso de «post-quantum» (no es un error)

El cliente SSH del Acer puede avisar que no usa un intercambio de claves *post-quantum*, porque el OpenSSH de Windows es más antiguo. **No es grave**: la conexión sigue siendo usable. Para silenciar el aviso, en `~/.ssh/config`, dentro de `Host win1 win2`:

```
WarnWeakCrypto no-pq-kex
```

## Sesión tmux «oficina»

En el Acer se usa **tmux** (varias terminales en una ventana) con una sesión llamada `oficina` y **tres paneles**: a la izquierda el Acer; a la derecha, SSH a cada Windows.

El arranque previsto es el script `~/oficina.sh`.

Para volver a una sesión que ya estaba abierta:

```bash
tmux attach -t oficina
```

### Copiar y pegar en tmux

- Seleccionar: **Mayús** (Shift) y arrastrar con el ratón.
- Copiar / pegar: **Ctrl+Mayús+C** y **Ctrl+Mayús+V**.
- Para usar el ratón dentro de tmux, en `~/.tmux.conf` (o en la sesión):
  ```
  set -g mouse on
  ```
