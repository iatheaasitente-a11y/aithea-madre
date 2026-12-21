<#
.SYNOPSIS
    Alta de un bot personal aislado en win1 (P104). Hace los pasos del README en orden y se para donde
    hace falta una persona. Nunca imprime ni copia el fichero de secretos.

    .\alta.ps1 -Slug casa              1) crea C:\oficina\secretos\casa.env desde el ejemplo si no existe y para
                                       (Thea lo rellena con el Bloc de notas: token, chat y URL de Ollama de win3).
    .\alta.ps1 -Slug casa              2) con el fichero relleno: crea el usuario de la base y guarda su
                                       identificador en el fichero de secretos SIN mostrarlo; arranca el bot y
                                       pasa verificar_bot.py. Sale 0 solo si el bot queda sano y aislado.
    .\alta.ps1 -Slug casa -Comprobar   solo la comprobación (solo lectura).

    Reglas: el slug es una palabra (minúsculas, números y guion; ni nombres de personas ni números largos).
    Red propia bot_<slug>_red, volumen propio, sin puertos, sin la oficina y sin la red de la voz.
#>
param(
    [Parameter(Mandatory = $true)][string]$Slug,
    [switch]$Comprobar,
    [string]$Secretos = 'C:\oficina\secretos'
)
$ErrorActionPreference = 'Stop'
if ($Slug -notmatch '^[a-z][a-z0-9-]{1,19}$' -or $Slug -match '\d{4,}') {
    throw 'El slug no vale: una palabra corta en minúsculas (letras, números y guion), sin números largos.'
}
$aqui = $PSScriptRoot
$raiz = Split-Path $aqui -Parent
$proyecto = "bot-$Slug"
$fichero = Join-Path $Secretos "$Slug.env"
$env:BOT_SLUG = $Slug

function Verificar {
    $py = (Get-Command py -ErrorAction SilentlyContinue)
    # El informe va a la pantalla (Out-Host); la función devuelve SOLO el código de salida, para que «exit» reciba un entero.
    if ($py) { & py -3 (Join-Path $aqui 'verificar_bot.py') $proyecto | Out-Host } else { & python (Join-Path $aqui 'verificar_bot.py') $proyecto | Out-Host }
    return [int]$LASTEXITCODE
}

if ($Comprobar) { exit (Verificar) }

if (-not (docker image ls -q heimdall:local)) { throw 'Falta la imagen heimdall:local (ver README, «Pasos»).' }

if (-not (Test-Path $fichero)) {
    New-Item -ItemType Directory -Force $Secretos | Out-Null
    Copy-Item (Join-Path $aqui 'bot.env.example') $fichero
    Write-Output "Creado $fichero desde el ejemplo. Rellénalo en win1 con: notepad `"$fichero`""
    Write-Output 'Después vuelve a lanzar este script con el mismo -Slug.'
    exit 2
}

# ¿Está relleno? Solo se mira si cada clave tiene valor; los valores no se leen en pantalla.
$vacias = @(Select-String -Path $fichero -Pattern '^(TELEGRAM_BOT_TOKEN|TELEGRAM_CHAT_ID|HEIMDALL_OLLAMA_URL)=\s*$' | ForEach-Object { ($_.Line -split '=')[0] })
if ($vacias.Count) { Write-Output ("Faltan en el fichero de secretos: " + ($vacias -join ', ')); exit 2 }

Push-Location $aqui
try {
    if (Select-String -Path $fichero -Pattern '^HEIMDALL_USUARIO_ID=\s*$' -Quiet) {
        # El identificador va directo al fichero de secretos: no pasa por la pantalla ni por un log.
        $salida = docker compose -p $proyecto run --rm --no-deps -T bot sh -c 'echo /salir | python -m app.chatbot --database "$HEIMDALL_DATABASE"' 2>$null | Out-String
        $id = [regex]::Match($salida, '[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}').Value
        if (-not $id) { throw 'No se pudo crear el usuario de la base (mira «docker compose logs»).' }
        $texto = [IO.File]::ReadAllText($fichero) -replace '(?m)^HEIMDALL_USUARIO_ID=\s*$', "HEIMDALL_USUARIO_ID=$id"
        [IO.File]::WriteAllText($fichero, $texto, (New-Object Text.UTF8Encoding $false))
        Remove-Variable id, salida, texto
        Write-Output 'Usuario de la base creado y guardado en el fichero de secretos.'
    }
    docker compose -p $proyecto up -d
    if ($LASTEXITCODE -ne 0) { throw 'docker compose up ha fallado.' }
} finally { Pop-Location }

Write-Output 'Esperando a que el contenedor quede sano...'
foreach ($i in 1..24) {
    $salud = docker inspect $proyecto --format '{{.State.Health.Status}}' 2>$null
    if ($salud -eq 'healthy') { break }
    Start-Sleep 5
}
exit (Verificar)
