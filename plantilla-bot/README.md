# Plantilla de bot personal aislado

Un bot familiar o personal sale de esta carpeta en unos minutos. Usa la imagen
`heimdall:local`, una red propia y un volumen SQLite propio. No se une a la red
de la oficina y no publica puertos.

Los secretos van solo en `C:\oficina\secretos\<bot>.env` en win1. Esa copia no
se sube a git, no se imprime y no se pega en issues ni en chats.

## Qué queda fijo en el compose

- Imagen `heimdall:local` con `pull_policy: never` (no se descarga ni se
  reconstruye aquí).
- Disco de solo lectura, `cap_drop: [ALL]`, el usuario de la imagen, tope de
  memoria 512m y sin intercambio extra.
- Healthcheck: abre la base en solo lectura, o acepta el primer arranque si
  todavía no existe. No llama a Telegram y no imprime variables.
- Motor `ollama`, modelo principal `qwen3:30b`, respaldo `qwen3:8b` en
  `host.docker.internal` (el Ollama de win1, la máquina del contenedor).
- `HEIMDALL_HERRAMIENTAS_OFICINA` forzada a `0`, aunque el fichero de secretos
  diga otra cosa.
- Búsqueda web de solo lectura. El compose fija
  `HEIMDALL_BUSQUEDA_TIMEOUT`, `HEIMDALL_BUSQUEDA_MAX_BYTES` y deja
  `HEIMDALL_BUSQUEDA_URL` vacía. Un secreto no puede apuntarla a la red de
  casa ni a la oficina. No hay claves ni APIs de pago.
- La URL del Ollama de win3 no está en el repo. El programa solo acepta
  `localhost`, `host.docker.internal` o una IP de la red de casa. El nombre
  `win3` no sirve en esa variable: escríbela en el fichero de secretos.

## Nombre corto

`BOT_SLUG` es una palabra en minúsculas: letras, números y un guion. Nombra el
contenedor, la red y el volumen. No uses un nombre de persona ni un
identificador numérico. En los ejemplos el slug es `casa`: el contenedor se
llama `bot-casa`, la red `bot_casa_red` y el volumen `bot_casa_datos`.

## Alta rápida (P104)

`plantilla-bot\alta.ps1 -Slug casa` hace los pasos de abajo en orden y se para cuando hace falta una
persona:

1. La primera vez crea `C:\oficina\secretos\casa.env` desde el ejemplo y para. Thea lo rellena en win1.
2. La segunda vez crea el usuario de la base y guarda su identificador en el fichero de secretos, sin
   mostrarlo. Después arranca el bot y pasa `verificar_bot.py`. Sale con 0 solo si el bot queda sano y
   aislado.

`alta.ps1 -Slug casa -Comprobar` repite solo la comprobación.

## Lista de comprobación antes de dar el bot

- [ ] Slug sin nombre de persona ni números largos. Contenedor `bot-<slug>`, red `bot_<slug>_red`,
      volumen `bot_<slug>_datos`.
- [ ] Bot de Telegram nuevo (nunca el de la oficina ni el de otro bot) y un solo chat permitido.
- [ ] Secretos solo en `C:\oficina\secretos\<slug>.env` de win1: no se suben, no se imprimen, no se
      pegan en chats.
- [ ] `verificar_bot.py bot-<slug>` termina en 0: sano, solo lectura, 512m, sin privilegios, sin puertos,
      red propia, oficina apagada y Ollama de win1 y win3 alcanzables.
- [ ] Sin `win1_default`, sin `aithea_voz` y sin oficina-mcp: ni red, ni URL, ni token.
- [ ] Una nota corta al bot desde el chat permitido responde. Si escribe otro chat, no responde.
- [ ] La copia de su base se hace en win1, como la de Heimdall.

## Pasos

Hacen falta Docker en win1 y la imagen `heimdall:local`. Si
`docker image ls heimdall:local` no la lista, constrúyela una vez desde el
repo de heimdall y etiquétala `heimdall:local`. No hace falta reconstruirla
para cada bot.

### 1. Secretos, solo en win1

Desde la raíz de este repo:

```powershell
$env:BOT_SLUG = "casa"
New-Item -ItemType Directory -Force C:\oficina\secretos | Out-Null
Copy-Item plantilla-bot\bot.env.example "C:\oficina\secretos\$env:BOT_SLUG.env"
notepad "C:\oficina\secretos\$env:BOT_SLUG.env"
```

En el Bloc de notas rellena el token de un bot de Telegram nuevo (no el de la
oficina), el identificador del chat y la URL del Ollama de win3. Deja el
identificador de usuario vacío hasta el paso 2. Guarda como texto. No abras
después ese fichero con `Get-Content` ni lo copies a otro sitio.

### 2. Usuario de la base, una sola vez

Con `BOT_SLUG` definido, desde `plantilla-bot`:

```powershell
docker compose -p "bot-$env:BOT_SLUG" run --rm --no-deps bot sh -c 'echo /salir | python -m app.chatbot --database "$HEIMDALL_DATABASE"'
```

El comando imprime el identificador del usuario. Pégalo en
`HEIMDALL_USUARIO_ID` del fichero de secretos, en win1. No lo pegues en un
chat. Si repites el comando, crea otro usuario.

### 3. Arrancar

```powershell
docker compose -p "bot-$env:BOT_SLUG" up -d
```

### 4. Comprobar, solo lectura

En win1, desde la raíz del repo (hace falta Python 3; el lanzador `py` vale):

```powershell
py -3 plantilla-bot\verificar_bot.py "bot-$env:BOT_SLUG"
```

Tiene que terminar en cero. Comprueba que el contenedor está `healthy`, que no
resuelve los nombres de la oficina y que ve `qwen3:8b` en win1 y `qwen3:30b`
en win3. No abre el fichero de secretos ni imprime variables. El nombre `win3`
sirve para esta prueba de red; la URL que usa el programa sigue siendo la del
fichero de secretos.

## Parar

`docker compose -p "bot-$env:BOT_SLUG" down` conserva el volumen.
`down -v` borra la base de ese bot.

## Aislamiento

La única red es `bot_<slug>_red`. No añadas `win1_default`, `aithea_voz` ni
otra red de la oficina: el bot vería esos servicios y el script lo marca como
fallo.
