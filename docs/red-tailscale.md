# Red Tailscale

Tailscale une tus ordenadores y móviles como si estuvieran en la misma red privada, aunque estén en sitios distintos.

## Qué hay que saber

- Todas las máquinas usan **la misma cuenta** de Tailscale.
- Para hablar con otra máquina se usa su **nombre** (`acer`, `win1`, `win2`, `win3`), no su IP.
- Las IPs de Tailscale empiezan por `100.` y **solo se alcanzan dentro de tu red Tailscale** (la «tailnet»). Este repo es público, así que aquí no se apuntan IPs completas ni el nombre concreto de un nodo nuevo hasta que se escriba solo en el `~/.ssh/config` del Acer.
- En cada máquina puedes ver el estado con:
  ```bash
  tailscale status
  tailscale ip -4
  ```
  En Windows, en PowerShell: `tailscale status`.

## Nodos (7 de diciembre de 2026)

| Nombre | Qué es | Cómo llega al Acer |
|---|---|---|
| `acer` | Portátil Arch Linux, consola | — |
| `win1` | Windows, servidor (GPU y Ollama). SSH con clave OK | El 2-12 llegaba por un **relé** de Tailscale (DERP en Madrid), unos **110 ms**. No se ha vuelto a medir el camino. Un relé funciona, pero es más lento que un camino directo |
| `win2` | Windows, nodo de trabajo. SSH con clave OK | **En la red** (el 5-12 se entra por SSH). El 2-12 estuvo en «NoState / Tailscale is starting»; eso ya está resuelto |
| `win3` | Windows, nodo de trabajo remoto (en otra casa). Ollama con modelos pequeños | **Pendiente.** Se une con la misma cuenta de Tailscale. El nombre del nodo y la IP no se apuntan aquí |
| `móvil 1` | Móvil | En la misma cuenta |
| `móvil 2` | Móvil | En la misma cuenta |

Un camino «directo» es mejor (más rápido y no pasa por servidores de Tailscale). Si win1 está en la misma casa que el Acer y aun así usa relé, conviene revisar el cortafuegos o la red de ese Windows. win3 está en otra casa: un relé puede ser normal.

El 2-12, desde win2 no se pudo abrir el puerto 22 de win1 (timeout). El camino que sí está comprobado hoy es **Acer → win1** y **Acer → win2**. **Acer → win3** queda pendiente.

## Comprobar que se ven

Desde el Acer:

```bash
tailscale status
tailscale ping win1
tailscale ping win2
# Cuando win3 esté en la red, con el nombre que salga en Tailscale:
# tailscale ping <nombre-tailscale>
```

Si el ping responde, esa máquina está alcanzable por Tailscale.

## Si aparece «NoState / Tailscale is starting»

Eso le pasó a **win2** el 2 de diciembre de 2026. El programa se quedaba en «está arrancando» y no llegaba a unirse a la red. Reiniciar el servicio (`Restart-Service` de Tailscale) no bastó. Más adelante la máquina volvió a la red (el 5-12 el SSH desde el Acer funciona).

Si vuelve a pasar, en este orden:

1. **Reiniciar el Windows** y volver a mirar `tailscale status`.
2. Si sigue igual, **reinstalar Tailscale** e iniciar sesión otra vez con la misma cuenta.
3. Cuando `tailscale status` muestre la máquina como conectada, comprobar `ssh win1`, `ssh win2` o `ssh win3` desde el Acer.

Sin Tailscale, esa máquina no verá al resto por la cola `100.x`.
