# Hermes: bot de Bruno (hábitos y escritura diaria)

Hermes es el mismo programa que Heimdall (imagen local `heimdall:local`), pero en
un contenedor aparte, `hermes-bruno`, en **win1**:

- Base de datos propia en el volumen `hermes_bruno_datos` (nunca `heimdall-datos`).
- Secretos propios en `C:\oficina\secretos\bruno.env` (fuera de todo repo).
- Red propia `hermes_bruno_red`, sin unirse a la red de la oficina.
- Sin puertos publicados, usuario sin privilegios, disco de solo lectura.
- Memoria acotada a 512m, sin intercambio extra.
- Healthcheck: la base se abre en solo lectura, o el primer arranque todavía no
  la tiene. No llama a Telegram.
- Motor principal `qwen3:30b` (la URL va solo en `bruno.env`) y respaldo
  `qwen3:8b` en el Ollama de la propia máquina. `HEIMDALL_HERRAMIENTAS_OFICINA`
  queda en `0`: cero acceso a la oficina, a repos y a bases de otras personas.
- Búsqueda web de solo lectura con tiempo y tamaño fijos en el compose.
  `HEIMDALL_BUSQUEDA_URL` queda vacía, así un secreto no puede dirigirla a la
  red de casa ni a la oficina. No hay claves ni APIs de pago.

Primero se prueba con el chat ID de Thea y después se cambia al de Bruno.

## Antes de empezar

- Docker Desktop abierto en win1.
- La imagen `heimdall:local` existe: `docker image ls heimdall`. Si no, constrúyela una vez:
  `docker build -t heimdall:local $HOME\aithea\repos\heimdall`.
- Un bot de Telegram **nuevo** para Bruno (token de @BotFather). No reutilices el token
  de Heimdall: dos bots con el mismo token chocan (error 409).
- Esta carpeta en win1, desde la rama `feat/bot-hermes-bruno` de `aithea-madre`:
  ```powershell
  cd $HOME\aithea\repos
  if (-not (Test-Path aithea-madre)) { gh repo clone iatheaasitente-a11y/aithea-madre }
  git -C aithea-madre fetch origin
  git -C aithea-madre switch feat/bot-hermes-bruno
  ```

## Paso 1. Crear `C:\oficina\secretos\bruno.env` en win1

```powershell
New-Item -ItemType Directory -Force C:\oficina\secretos | Out-Null
if (-not (Test-Path C:\oficina\secretos\bruno.env)) {
  @'
TELEGRAM_BOT_TOKEN=
TELEGRAM_CHAT_ID=
HEIMDALL_USUARIO_ID=
'@ | Set-Content -Encoding ascii C:\oficina\secretos\bruno.env
}
notepad C:\oficina\secretos\bruno.env
```

En el Bloc de notas rellena `TELEGRAM_BOT_TOKEN` con el token nuevo y
`TELEGRAM_CHAT_ID` con **tu** chat ID (Thea). Deja `HEIMDALL_USUARIO_ID=` vacío
por ahora. Así el token no queda en el historial de PowerShell ni en ningún chat.
Guarda como texto sin formato (codificación ANSI o UTF-8).

## Paso 2. Crear el usuario «Bruno» en la base de datos aislada

```powershell
cd $HOME\aithea\repos\aithea-madre\bots\bruno
docker compose -p hermes-bruno run --rm --no-deps hermes-bruno sh -c 'echo /salir | python -m app.chatbot --database "$HEIMDALL_DATABASE" --nombre Bruno'
```

Imprime una línea `Usuario creado: <uuid>`. Abre otra vez `notepad C:\oficina\secretos\bruno.env`
y pega ese UUID en `HEIMDALL_USUARIO_ID=`. Ejecuta este paso **una sola vez**: cada vez
crea un usuario nuevo.

## Paso 3. Arrancar

```powershell
docker compose -p hermes-bruno up -d
docker compose -p hermes-bruno ps
docker compose -p hermes-bruno logs --tail 50 hermes-bruno
```

En los logs debe salir `Heimdall escuchando en Telegram.` (el programa se llama
Heimdall por dentro; es normal). Si falta alguna variable o el UUID no existe en
esta base, el log lo dice y el contenedor se reinicia. `docker compose ps` debe
mostrar `healthy`. Tras recrear el contenedor, desde la raíz del repo:

```powershell
py -3 plantilla-bot\verificar_bot.py hermes-bruno
```

Esa comprobación es de solo lectura: no abre el fichero de secretos ni imprime variables.

## Paso 4. Probar desde Telegram (con el chat ID de Thea)

1. Abre el chat con el bot nuevo de Bruno y escribe `/start` o «hola».
2. La primera vez responde: «Antes de activar Telegram, indica tu zona horaria IANA
   (por ejemplo, Europe/Madrid).». Escribe `Europe/Madrid`.
3. Después procesa el primer mensaje. Prueba hábitos, por ejemplo «crea el hábito beber agua».

Ojo: la zona horaria queda guardada en el usuario «Bruno». Si la confirmas tú en la
prueba, a Bruno no se la volverá a preguntar (y tus mensajes de prueba quedan en su
historial). Para que Bruno empiece limpio, ver «Empezar de cero» abajo.

## Paso 5. Cambiar al chat ID de Bruno

1. Bruno escribe `/start` a @userinfobot y te pasa su ID numérico.
2. `notepad C:\oficina\secretos\bruno.env`: pon el ID de Bruno en `TELEGRAM_CHAT_ID=`
   **en lugar** del tuyo (no dejes los dos: compartirían datos).
3. Recrear el contenedor para que lea el fichero:
   `docker compose -p hermes-bruno up -d --force-recreate`
4. Bruno escribe `/start` al bot.

## Parar y empezar de cero

- Parar sin perder datos: `docker compose -p hermes-bruno down`.
- **No** uses `down -v` salvo que quieras borrar los datos de Bruno.
- Empezar de cero (borra hábitos y conversación de la prueba):
  `docker compose -p hermes-bruno down -v`, y repite los pasos 2 y 3.

## Voz (P95, opcional)

Hermes puede entender **notas de voz** y contestar también con voz, con el servicio de voz local de la oficina
(faster-whisper + Piper, aithea#48). El audio de Bruno no sale de win1 y no se guarda.

Hace falta:
1. La imagen `heimdall:local` construida con heimdall#38 (cliente de voz).
2. El servicio `voz` de la flota en marcha (red interna `aithea_voz`).

Entonces:

```powershell
cd $HOME\aithea\repos\aithea-madre\bots\bruno
docker compose -p hermes-bruno -f docker-compose.yml -f docker-compose.voz.yml up -d --force-recreate
```

Sin `docker-compose.voz.yml`, Hermes sigue igual, solo con texto; si le mandan una nota de voz, contesta que aún
no está activa.

