# Acceso SSH

Desde el Acer se puede abrir una terminal en cada Windows a través de Tailscale, por SSH. El puerto 22 solo se acepta desde la red Tailscale, no desde Internet. En este documento solo se usan los nombres `acer`, `win1`, `win2` y `win3`. El usuario de cada máquina está en el alias SSH del Acer (`~/.ssh/config`), no se escribe aquí.

## Estado actual (7 de diciembre de 2026)

| Nombre | SSH desde el Acer |
|---|---|
| `win1` | **Funciona con clave**, sin pedir contraseña |
| `win2` | **Funciona con clave**. El 4-12 se cortó por timeout en el puerto 22; Thea volvió a entrar el 5-12. En el Acer quedó `ServerAliveInterval 30` para evitar cortes |
| `win3` | **Pendiente.** El alias se añadirá cuando se sepa el nombre de Tailscale y el usuario de Windows. Plantilla abajo, solo con placeholders |

El camino **entre** los Windows (y de un Windows hacia el Acer) no se da por hecho: esas llaves solo se crean con el sí de Thea. El 2-12, win2 no alcanzaba el puerto 22 de win1 (timeout).

## Qué hay instalado en los Windows

1. Servidor OpenSSH, con:
   ```powershell
   Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
   ```
2. El servicio `sshd` arranca solo (inicio automático).
3. Regla de cortafuegos llamada **SSH Tailscale**: tráfico **TCP puerto 22**, solo desde el rango de Tailscale `100.64.0.0/10`.

En win3 estos pasos se hacen una vez, en esa máquina, y luego se copia la clave del Acer (con el sí de Thea), igual que en win1 y win2.

## Claves (no contraseñas en este repo)

En Windows, si el usuario es administrador, OpenSSH no usa la carpeta `.ssh` de ese usuario, sino este fichero:

```
C:\ProgramData\ssh\administrators_authorized_keys
```

En **win1** y en **win2** ese fichero ya tiene la clave pública del Acer. Los permisos se dejaron solo para **Administradores** y **SYSTEM** (con `icacls`). Si otros usuarios pueden leer o escribir ese fichero, OpenSSH ignora las claves. En **win3** esto queda pendiente.

La clave privada se queda en el Acer (`~/.ssh/`), nunca en este repositorio.

### Cómo se copió la clave

En el Acer hay un script de ayuda, `~/copiar-clave.sh` (lo escribió Claude Code). Hace esto: se conecta con `ssh -t`, hace una copia de seguridad del fichero de claves (extensión `.bak`), escribe la clave, ajusta los permisos (`icacls`) y reinicia `sshd`.

Ese plan ya se usó en win1. En win2, cuando Tailscale estuvo bien, se copió la clave (el detalle del 2-12, cuando Tailscale estaba en «NoState», está en el historial del [README](../README.md)).

### Contraseña temporal (cambiarla)

En win1 y win2 se puso una **contraseña local débil y temporal**, solo para poder copiar la clave la primera vez. **No se escribe aquí.**

Como el acceso con clave ya funciona en esas dos máquinas, queda pendiente (con el sí de Thea):

1. Cambiar esa contraseña por una **fuerte**.
2. En `C:\ProgramData\ssh\sshd_config` poner `PasswordAuthentication no` y reiniciar `sshd`, para que ya no se pueda entrar con contraseña.

## Desde el Acer

Los alias `win1` y `win2` están en `~/.ssh/config`:

```bash
ssh win1
ssh win2
```

Cuando win3 esté en la red, se añade este bloque (solo placeholders; se sustituyen en el Acer, no en este repo):

```
Host win3
  HostName <nombre-tailscale>
  User <usuario>
  ServerAliveInterval 30
```

Luego, desde el Acer: `ssh win3`.

### Aviso de «post-quantum» (no es un error)

El cliente SSH del Acer puede avisar que no usa un intercambio de claves *post-quantum*, porque el OpenSSH de Windows es más antiguo. **No es grave**: la conexión sigue siendo usable. Para silenciar el aviso, en `~/.ssh/config`, dentro de `Host win1 win2` (y `win3` cuando exista):

```
WarnWeakCrypto no-pq-kex
```

Para evitar cortes por inactividad, en el mismo `Host *` o en `Host win1 win2`:

```
ServerAliveInterval 30
```

## Sesión tmux «oficina»

En el Acer se usa **tmux** (varias terminales en una ventana) con una sesión llamada `oficina`. Hoy hay **tres paneles**: a la izquierda el Acer; a la derecha, SSH a win1 y a win2. Cuando win3 esté listo se puede añadir otro panel, sin mezclar la instalación con la parte del Acer.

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
