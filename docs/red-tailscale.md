# Red Tailscale

Tailscale une tus ordenadores y móviles como si estuvieran en la misma red privada, aunque estén en sitios distintos.

## Qué hay que saber

- Todas las máquinas usan **la misma cuenta** de Tailscale.
- Para hablar con otra máquina se usa su **nombre** (`acer`, `desktop-21gtfc0`, …), no su IP.
- Las IPs de Tailscale empiezan por `100.` y **solo se alcanzan dentro de tu red Tailscale** (la «tailnet»). Este repo es público, así que aquí no se apuntan IPs completas.
- En cada máquina puedes ver el estado con:
  ```bash
  tailscale status
  tailscale ip -4
  ```

## Nodos (2 de diciembre de 2026)

| Nombre Tailscale | Qué es | Cómo llega al Acer |
|---|---|---|
| `acer` | Portátil Linux, máquina central | — |
| `desktop-21gtfc0` | Windows | Directo por la red de casa, unos **2 ms** |
| `desktop-6n2o00q` | Windows | Por un **relé** de Tailscale (DERP en Madrid), unos **110 ms**. Puede ser otra red, un cortafuegos o que Tailscale no haya encontrado un camino directo |
| `iphone-11` | iPhone | En la misma cuenta |
| `redmi-15c` | Redmi | En la misma cuenta |

Un camino «directo» es mejor (más rápido y no pasa por servidores de Tailscale). Un «relé» funciona, pero es más lento. Si `desktop-6n2o00q` está en la misma casa que el Acer y aun así usa relé, conviene revisar el cortafuegos o la red de ese Windows.

## Comprobar que se ven

Desde el Acer:

```bash
tailscale status
tailscale ping desktop-21gtfc0
tailscale ping desktop-6n2o00q
```

Si el ping responde, esa máquina está alcanzable por Tailscale.
