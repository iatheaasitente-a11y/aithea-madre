"""Comprueba un bot ya desplegado, en solo lectura y sin secretos.

Usa ``docker inspect`` con un formato fijo y ``docker exec`` de consultas GET.
No abre ficheros, no vuelca el entorno y no imprime direcciones ni variables.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from collections.abc import Callable
from dataclasses import dataclass

NOMBRE = re.compile(r"^[a-z][a-z0-9-]{0,40}$")
MEMORIA = 512 * 1024 * 1024
REDES_OFICINA = frozenset({"win1_default", "aithea_voz", "bridge", "host"})
SALUD_CONOCIDA = frozenset({"healthy", "unhealthy", "starting", "sin-healthcheck"})
ESTADOS_OLLAMA = frozenset({"presente", "ausente", "inalcanzable"})
SERVICIOS_OFICINA = (
    "pagina",
    "panel",
    "heimdall",
    "vigilante",
    "colmena",
    "telegram",
    "voz",
    "latido",
    "win1-pagina-1",
    "win1-voz-1",
    "win1-heimdall-1",
    "win1-telegram-1",
)
MODELO_WIN1 = "qwen3:8b"
MODELO_WIN3 = "qwen3:30b"
URL_WIN1 = "http://host.docker.internal:11434/api/tags"
URL_WIN3 = "http://win3:11434/api/tags"
FORMATO = (
    "{{if .State.Health}}{{.State.Health.Status}}{{else}}sin-healthcheck{{end}}\n"
    "{{.HostConfig.ReadonlyRootfs}}\n"
    "{{.HostConfig.Memory}}\n"
    "{{.HostConfig.MemorySwap}}\n"
    "{{.HostConfig.Privileged}}\n"
    "{{json .HostConfig.CapDrop}}\n"
    "{{json .HostConfig.CapAdd}}\n"
    "{{json .HostConfig.PortBindings}}\n"
    "{{.HostConfig.NetworkMode}}\n"
    "{{range $nombre, $ignorar := .NetworkSettings.Networks}}{{$nombre}}\n{{end}}"
)
CODIGO_BANDERA = (
    "import os\n"
    "marca = os.environ.get('HEIMDALL_HERRAMIENTAS_OFICINA', '')\n"
    "print('apagada' if marca == '0' else 'ausente' if marca == '' else 'encendida')\n"
)
CAMPOS_INSPECT = 9
Correr = Callable[[list[str]], tuple[int, str]]


@dataclass(frozen=True)
class Parte:
    """Una línea del informe y si esa comprobación cuadra."""

    ok: bool
    linea: str


@dataclass(frozen=True)
class Informe:
    """Resultado listo para imprimir. Las líneas no llevan secretos."""

    ok: bool
    lineas: tuple[str, ...]


def codigo_servicios() -> str:
    """Consulta DNS de los servicios de la oficina. No imprime direcciones."""
    lista = ", ".join(repr(nombre) for nombre in SERVICIOS_OFICINA)
    return (
        "import socket\n"
        "socket.setdefaulttimeout(2)\n"
        f"nombres = ({lista})\n"
        "vistos = []\n"
        "for nombre in nombres:\n"
        "    try:\n"
        "        socket.getaddrinfo(nombre, None)\n"
        "    except OSError:\n"
        "        continue\n"
        "    vistos.append(nombre)\n"
        "print('aislado' if not vistos else 'visible ' + ' '.join(vistos))\n"
    )


def codigo_ollama() -> str:
    """GET de /api/tags en win1 y win3. Solo dice si el modelo está."""
    return f"""import json
import urllib.request

class SinRedireccion(urllib.request.HTTPErrorProcessor):
    def http_response(self, request, response):
        return response
    https_response = http_response

def ver(url, modelo):
    try:
        abridor = urllib.request.build_opener(SinRedireccion)
        with abridor.open(url, timeout=4) as respuesta:
            if respuesta.status != 200:
                return "inalcanzable"
            datos = json.loads(respuesta.read(1_000_000))
    except Exception:
        return "inalcanzable"
    encontrados = []
    modelos = datos.get("models") if isinstance(datos, dict) else None
    for item in modelos or []:
        if isinstance(item, dict) and isinstance(item.get("name"), str):
            encontrados.append(item["name"].split("@", 1)[0])
    coincide = any(
        nombre == modelo or nombre.startswith(modelo + "-")
        for nombre in encontrados
    )
    return "presente" if coincide else "ausente"

print(
    "win1 " + ver({URL_WIN1!r}, {MODELO_WIN1!r})
    + " win3 " + ver({URL_WIN3!r}, {MODELO_WIN3!r})
)
"""


def parsear_inspect(salida: str) -> list[Parte]:
    """Traduce el formato fijo de inspect a líneas seguras."""
    lineas = salida.splitlines()
    if len(lineas) < CAMPOS_INSPECT:
        return [Parte(False, "inspeccion incompleta")]
    salud, solo, memoria, intercambio, privilegiado, capdrop, capadd, puertos, modo = (
        lineas[:CAMPOS_INSPECT]
    )
    redes = [linea for linea in lineas[CAMPOS_INSPECT:] if linea]
    partes = [
        Parte(
            salud == "healthy",
            f"salud {salud if salud in SALUD_CONOCIDA else 'desconocida'}",
        ),
        Parte(
            solo == "true", "solo-lectura si" if solo == "true" else "solo-lectura no"
        ),
        _memoria(memoria, intercambio),
        _privilegiado(privilegiado),
        _capacidades(capdrop, capadd),
        Parte(
            _sin_puertos(puertos),
            "puertos ninguno" if _sin_puertos(puertos) else "puertos publicados",
        ),
        *_red(modo, redes),
    ]
    return partes


def parsear_bandera(codigo: int, salida: str) -> Parte:
    """La bandera de oficina tiene que estar en 0. No se copia otro valor."""
    if codigo != 0:
        return Parte(False, "oficina no comprobada")
    texto = salida.strip()
    if texto == "apagada":
        return Parte(True, "oficina apagada")
    if texto == "ausente":
        return Parte(False, "oficina ausente")
    if texto == "encendida":
        return Parte(False, "oficina encendida")
    return Parte(False, "oficina respuesta-inesperada")


def parsear_servicios(codigo: int, salida: str) -> Parte:
    """Aislado, o visible solo con nombres de la lista conocida."""
    if codigo != 0:
        return Parte(False, "servicios no comprobados")
    texto = salida.strip()
    if texto == "aislado":
        return Parte(True, "servicios aislado")
    if not texto.startswith("visible "):
        return Parte(False, "servicios respuesta-inesperada")
    vistos = texto.split()[1:]
    if not vistos or any(nombre not in SERVICIOS_OFICINA for nombre in vistos):
        return Parte(False, "servicios respuesta-inesperada")
    return Parte(False, "servicios visible " + " ".join(vistos))


def parsear_ollama(codigo: int, salida: str) -> list[Parte]:
    """Dos palabras fijas por máquina. Cualquier otra salida se descarta."""
    if codigo != 0:
        return [
            Parte(False, "ollama-win1 no comprobado"),
            Parte(False, "ollama-win3 no comprobado"),
        ]
    partes = salida.split()
    if (
        len(partes) != 4
        or partes[0] != "win1"
        or partes[2] != "win3"
        or partes[1] not in ESTADOS_OLLAMA
        or partes[3] not in ESTADOS_OLLAMA
    ):
        return [
            Parte(False, "ollama-win1 respuesta-inesperada"),
            Parte(False, "ollama-win3 respuesta-inesperada"),
        ]
    return [
        Parte(partes[1] == "presente", f"ollama-win1 {partes[1]}"),
        Parte(partes[3] == "presente", f"ollama-win3 {partes[3]}"),
    ]


def verificar(nombre: str, correr: Correr) -> Informe:
    """Inspecciona el contenedor y las dos consultas de red. No lee secretos."""
    if NOMBRE.fullmatch(nombre) is None:
        return Informe(False, ("nombre no valido",))
    try:
        codigo, salida = correr(["docker", "inspect", "--format", FORMATO, nombre])
    except FileNotFoundError:
        return Informe(False, ("docker no disponible",))
    if codigo != 0:
        return Informe(False, ("contenedor no encontrado",))
    partes = parsear_inspect(salida)
    consultas = (
        (["docker", "exec", nombre, "python", "-c", CODIGO_BANDERA], parsear_bandera),
        (
            ["docker", "exec", nombre, "python", "-c", codigo_servicios()],
            parsear_servicios,
        ),
        (["docker", "exec", nombre, "python", "-c", codigo_ollama()], parsear_ollama),
    )
    for argv, parser in consultas:
        try:
            codigo, salida = correr(argv)
        except FileNotFoundError:
            return Informe(False, ("docker no disponible",))
        resultado = parser(codigo, salida)
        partes.extend(resultado if isinstance(resultado, list) else [resultado])
    return Informe(
        all(parte.ok for parte in partes), tuple(parte.linea for parte in partes)
    )


def main(argv: list[str] | None = None) -> int:
    """Imprime el informe y devuelve 0 solo si todo cuadra."""
    argumentos = list(sys.argv[1:] if argv is None else argv)
    if len(argumentos) != 1:
        print("uso: verificar_bot.py <contenedor>")
        return 2
    informe = verificar(argumentos[0], _correr)
    for linea in informe.lineas:
        print(linea)
    return 0 if informe.ok else 1


def _correr(argv: list[str]) -> tuple[int, str]:
    try:
        proceso = subprocess.run(
            argv,
            check=False,
            capture_output=True,
            text=True,
            timeout=30,
        )
    except subprocess.TimeoutExpired:
        return 1, ""
    return proceso.returncode, proceso.stdout


def _memoria(memoria: str, intercambio: str) -> Parte:
    tope = _entero(memoria)
    swap = _entero(intercambio)
    if tope == MEMORIA and swap == MEMORIA:
        return Parte(True, "memoria 512m")
    return Parte(False, "memoria distinta")


def _privilegiado(texto: str) -> Parte:
    if texto == "false":
        return Parte(True, "privilegiado no")
    if texto == "true":
        return Parte(False, "privilegiado si")
    return Parte(False, "privilegiado desconocido")


def _capacidades(capdrop: str, capadd: str) -> Parte:
    try:
        descartadas = json.loads(capdrop)
        anadidas = json.loads(capadd)
    except json.JSONDecodeError:
        return Parte(False, "capacidades desconocidas")
    recortadas = isinstance(descartadas, list) and "ALL" in descartadas
    limpias = anadidas in (None, [])
    if recortadas and limpias:
        return Parte(True, "capacidades recortadas")
    return Parte(False, "capacidades distintas")


def _sin_puertos(texto: str) -> bool:
    limpio = texto.strip()
    if limpio in {"", "null", "{}", "map[]"}:
        return True
    try:
        valor = json.loads(limpio)
    except json.JSONDecodeError:
        return False
    return valor in (None, {}, [])


def _red(modo: str, redes: list[str]) -> list[Parte]:
    if modo == "host" or modo.startswith("container:"):
        return [Parte(False, "red de anfitrion")]
    prohibidas = [nombre for nombre in redes if nombre in REDES_OFICINA]
    if prohibidas:
        return [Parte(False, "red de oficina " + " ".join(prohibidas))]
    if len(redes) != 1:
        return [Parte(False, "red ninguna" if not redes else "red distinta")]
    nombre = redes[0]
    if re.fullmatch(r"[A-Za-z][A-Za-z0-9_.-]{0,60}", nombre) is None:
        return [Parte(False, "red no aislada")]
    return [Parte(True, f"red {nombre}")]


def _entero(texto: str) -> int | None:
    try:
        return int(texto)
    except ValueError:
        return None


if __name__ == "__main__":
    sys.exit(main())
