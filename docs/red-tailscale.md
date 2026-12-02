# Red Tailscale

Tailscale une tus ordenadores y móviles como si estuvieran en la misma red privada, aunque estén en sitios distintos.

## Qué hay que saber

- Todas las máquinas usan **la misma cuenta** de Tailscale.
- Para hablar con otra máquina se usa su **nombre** (`acer`, `desktop-21gtfc0`, …) o el alias SSH (`win1`, `win2`), no su IP.
- Las IPs de Tailscale empiezan por `100.` y **solo se alcanzan dentro de tu red Tailscale** (la «tailnet»). Este repo es público, así que aquí no se apuntan IPs completas.
- En cada máquina puedes ver el estado con:
  ```bash
  tailscale status
  tailscale ip -4
  ```
  En Windows, en PowerShell: `tailscale status`.

## Nodos (2 de diciembre de 2026, noche)

| Alias | Nombre Tailscale | Qué es | Cómo llega al Acer |
|---|---|---|---|
| — | `acer` | Portátil Arch Linux, máquina central | — |
| `win1` | `desktop-6n2o00q` | Windows, SSH con clave OK | Por un **relé** de Tailscale (DERP en Madrid), unos **110 ms**. Puede ser otra red, un cortafuegos o que Tailscale no haya encontrado un camino directo |
| `win2` | `desktop-21gtfc0` | Windows | **Ahora mismo no está bien en Tailscale:** el estado es «NoState / Tailscale is starting». Antes llegó por la red de casa, unos 2 ms. Pendiente: reiniciar el Windows o reinstalar Tailscale |
| — | `iphone-11` | iPhone | En la misma cuenta |
| — | `redmi-15c` | Redmi | En la misma cuenta |

Un camino «directo» es mejor (más rápido y no pasa por servidores de Tailscale). Un «relé» funciona, pero es más lento. Si `desktop-6n2o00q` está en la misma casa que el Acer y aun así usa relé, conviene revisar el cortafuegos o la red de ese Windows.

Desde win2 no se pudo abrir el puerto 22 de win1 (timeout). El camino que sí está comprobado es Acer → win1.

## Comprobar que se ven

Desde el Acer:

```bash
tailscale status
tailscale ping desktop-21gtfc0
tailscale ping desktop-6n2o00q
```

Si el ping responde, esa máquina está alcanzable por Tailscale.

## Si aparece «NoState / Tailscale is starting»

Eso le pasó a **win2** (`desktop-21gtfc0`) el 2 de diciembre de 2026. El programa se queda en «está arrancando» y no llega a unirse a la red.

Qué se ha intentado ya:

- Reiniciar el servicio (`Restart-Service` de Tailscale) — **no bastó**.

Qué hacer después, en este orden:

1. **Reiniciar el Windows** y volver a mirar `tailscale status`.
2. Si sigue igual, **reinstalar Tailscale** e iniciar sesión otra vez con la misma cuenta.
3. Cuando `tailscale status` en win2 muestre la máquina como conectada, entonces se puede copiar la clave SSH (ver [acceso-ssh.md](acceso-ssh.md)). Sin Tailscale, win2 no verá el Acer por la cola `100.x`.

En el Acer, `tailscale status` también ayuda: si win2 no aparece como conectado, no intentes aún el `ssh win2` ni servir la clave por HTTP.
