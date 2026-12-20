"""El verificador no lee secretos y no repite salidas inesperadas."""

import importlib.util
import io
import json
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import pytest

RUTA = Path(__file__).resolve().parents[1] / "plantilla-bot" / "verificar_bot.py"
MEMORIA = str(512 * 1024 * 1024)
PUNTO = "."


def _cargar():
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("verificar_bot", RUTA)
    modulo = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = modulo
    spec.loader.exec_module(modulo)
    return modulo


def _cuadricula(*trozos: str) -> str:
    return PUNTO.join(trozos)


def _inspect(**cambios) -> str:
    base = {
        "salud": "healthy",
        "solo": "true",
        "memoria": MEMORIA,
        "intercambio": MEMORIA,
        "privilegiado": "false",
        "capdrop": '["ALL"]',
        "capadd": "null",
        "puertos": "null",
        "modo": "bot_casa_red",
        "redes": ["bot_casa_red"],
    }
    base.update(cambios)
    orden = [
        "salud",
        "solo",
        "memoria",
        "intercambio",
        "privilegiado",
        "capdrop",
        "capadd",
        "puertos",
        "modo",
    ]
    return "\n".join([base[clave] for clave in orden] + base["redes"]) + "\n"


class _Docker:
    def __init__(self, **salidas):
        self.salidas = {
            "inspect": (0, _inspect()),
            "bandera": (0, "apagada\n"),
            "servicios": (0, "aislado\n"),
            "ollama": (0, "win1 presente win3 presente\n"),
        }
        self.salidas.update(salidas)
        self.llamadas = []

    def __call__(self, argv):
        self.llamadas.append(list(argv))
        if argv[1] == "inspect":
            return self.salidas["inspect"]
        codigo = argv[-1]
        if "HEIMDALL_HERRAMIENTAS_OFICINA" in codigo:
            return self.salidas["bandera"]
        if "getaddrinfo" in codigo:
            return self.salidas["servicios"]
        if "def ver(" in codigo:
            return self.salidas["ollama"]
        raise AssertionError(argv[1])


@pytest.fixture(name="mod")
def _mod():
    return _cargar()


def _texto(informe) -> str:
    return "\n".join(informe.lineas)


def test_bot_sano(mod):
    docker = _Docker()
    informe = mod.verificar("bot-casa", docker)
    assert informe.ok
    texto = _texto(informe)
    assert "salud healthy" in texto
    assert "memoria 512m" in texto
    assert "solo-lectura si" in texto
    assert "capacidades recortadas" in texto
    assert "privilegiado no" in texto
    assert "red bot_casa_red" in texto
    assert "puertos ninguno" in texto
    assert "oficina apagada" in texto
    assert "servicios aislado" in texto
    assert "ollama-win1 presente" in texto
    assert "ollama-win3 presente" in texto
    assert all(llamada[0] == "docker" for llamada in docker.llamadas)
    assert all(llamada[1] in {"inspect", "exec"} for llamada in docker.llamadas)
    for llamada in docker.llamadas:
        texto = " ".join(llamada).replace("os.environ", "")
        assert ".env" not in texto
        assert "printenv" not in texto
    assert len(docker.llamadas) == 4


def test_nombre_rechazado_sin_llamar_a_docker(mod):
    docker = _Docker()
    for nombre in ("casa.env", "../bot", "", "Bot", "bot_casa"):
        informe = mod.verificar(nombre, docker)
        assert not informe.ok
        assert informe.lineas == ("nombre no valido",)
    assert docker.llamadas == []


def test_no_repite_un_fallo_de_inspect(mod):
    secreto = "marca-" + "x" * 24
    docker = _Docker(inspect=(1, secreto))
    informe = mod.verificar("bot-casa", docker)
    assert not informe.ok
    assert informe.lineas == ("contenedor no encontrado",)
    assert secreto not in _texto(informe)
    assert len(docker.llamadas) == 1


def test_red_de_oficina_y_puertos_sin_volver_a_imprimir_direcciones(mod):
    direccion = _cuadricula("203", "0", "113", "10")
    puertos = '{"9/tcp":[{"HostIp":"' + direccion + '","HostPort":"9"}]}'
    docker = _Docker(
        inspect=(
            0,
            _inspect(
                puertos=puertos,
                redes=["bot_casa_red", "aithea_voz"],
                modo="bot_casa_red",
            ),
        )
    )
    informe = mod.verificar("bot-casa", docker)
    assert not informe.ok
    texto = _texto(informe)
    assert "red de oficina aithea_voz" in texto
    assert "puertos publicados" in texto
    assert direccion not in texto
    assert not re.search(r"(?:\d{1,3}\.){3}\d{1,3}", texto)


def test_memoria_distinta_no_imprime_el_numero(mod):
    raro = str(10**9)
    docker = _Docker(inspect=(0, _inspect(memoria=raro, intercambio=raro)))
    informe = mod.verificar("bot-casa", docker)
    assert not informe.ok
    assert "memoria distinta" in _texto(informe)
    assert raro not in _texto(informe)


def test_bandera_encendida_y_servicio_visible(mod):
    docker = _Docker(bandera=(0, "encendida\n"), servicios=(0, "visible panel\n"))
    informe = mod.verificar("bot-casa", docker)
    assert not informe.ok
    assert "oficina encendida" in _texto(informe)
    assert "servicios visible panel" in _texto(informe)


def test_salida_inesperada_no_se_copia(mod):
    secreto = "marca-" + "y" * 24
    direccion = _cuadricula("198", "51", "100", "10")
    docker = _Docker(
        bandera=(0, secreto + "\n"),
        servicios=(0, "visible " + direccion + "\n"),
        ollama=(0, "win1 " + direccion + " win3 presente\n"),
    )
    informe = mod.verificar("bot-casa", docker)
    texto = _texto(informe)
    assert "oficina respuesta-inesperada" in texto
    assert "servicios respuesta-inesperada" in texto
    assert "ollama-win1 respuesta-inesperada" in texto
    assert secreto not in texto
    assert direccion not in texto


def test_ollama_ausente(mod):
    docker = _Docker(ollama=(0, "win1 presente win3 ausente\n"))
    informe = mod.verificar("bot-casa", docker)
    assert not informe.ok
    assert "ollama-win3 ausente" in _texto(informe)


def test_docker_ausente(mod):
    def correr(_argv):
        raise FileNotFoundError("docker")

    informe = mod.verificar("bot-casa", correr)
    assert informe.lineas == ("docker no disponible",)


def test_fuente_sin_lectura_de_secretos(mod):
    fuente = RUTA.read_text(encoding="utf-8")
    assert re.search(r"(?<![\w.])open\(", fuente) is None
    assert ".env" not in fuente.replace("os.environ", "")
    assert "printenv" not in fuente
    assert "shell=True" not in fuente
    assert ".Config.Env" not in mod.FORMATO
    assert fuente.count("os.environ") == 1
    assert "os.environ[" not in fuente
    compile(mod.CODIGO_BANDERA, "<bandera>", "exec")
    compile(mod.codigo_servicios(), "<servicios>", "exec")
    compile(mod.codigo_ollama(), "<ollama>", "exec")


def test_la_bandera_no_imprime_otras_variables(mod, monkeypatch):
    secreto = "marca-" + "z" * 24
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", secreto)
    monkeypatch.setenv("HEIMDALL_HERRAMIENTAS_OFICINA", "0")
    salida = io.StringIO()
    with redirect_stdout(salida):
        exec(mod.CODIGO_BANDERA, {})  # noqa: S102
    assert salida.getvalue() == "apagada\n"
    assert secreto not in salida.getvalue()

    monkeypatch.setenv("HEIMDALL_HERRAMIENTAS_OFICINA", secreto)
    salida = io.StringIO()
    with redirect_stdout(salida):
        exec(mod.CODIGO_BANDERA, {})  # noqa: S102
    assert salida.getvalue() == "encendida\n"
    assert secreto not in salida.getvalue()


def test_dns_no_imprime_direcciones(mod, monkeypatch):
    direccion = _cuadricula("203", "0", "113", "50")

    def resolver(nombre, _puerto):
        if nombre == "voz":
            return [(2, 1, 0, "", (direccion, 0))]
        raise OSError("no")

    monkeypatch.setattr("socket.getaddrinfo", resolver)
    salida = io.StringIO()
    with redirect_stdout(salida):
        exec(mod.codigo_servicios(), {})  # noqa: S102
    assert salida.getvalue().strip() == "visible voz"
    assert direccion not in salida.getvalue()


def test_ollama_no_sigue_redirecciones_ni_imprime_errores(mod):
    direccion = _cuadricula("203", "0", "113", "9")
    leido = {"si": False}

    class _Respuesta:
        def __init__(self, status, cuerpo=b"{}"):
            self.status = status
            self._cuerpo = cuerpo

        def read(self, _tamano):
            leido["si"] = True
            return self._cuerpo

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

    class _Abridor:
        def open(self, url, timeout):
            assert timeout == 4
            if "win3" in url:
                raise OSError("fallo " + direccion)
            return _Respuesta(302, b"no-leer")

    salida = io.StringIO()
    with (
        patch("urllib.request.build_opener", return_value=_Abridor()),
        redirect_stdout(salida),
    ):
        exec(mod.codigo_ollama(), {})  # noqa: S102
    assert salida.getvalue().strip() == "win1 inalcanzable win3 inalcanzable"
    assert direccion not in salida.getvalue()
    assert not leido["si"]


def test_modelo_con_sufijo_cuenta_y_un_nombre_corto_no(mod):
    class _Respuesta:
        def __init__(self, cuerpo):
            self.status = 200
            self._cuerpo = cuerpo

        def read(self, _tamano):
            return self._cuerpo

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

    class _Abridor:
        def open(self, url, timeout):
            assert timeout == 4
            if "win3" in url:
                nombres = ["qwen3:30b-a3b", "qwen3:3b"]
            else:
                nombres = ["qwen3:8"]
            cuerpo = json.dumps({"models": [{"name": nombre} for nombre in nombres]})
            return _Respuesta(cuerpo.encode())

    salida = io.StringIO()
    with (
        patch("urllib.request.build_opener", return_value=_Abridor()),
        redirect_stdout(salida),
    ):
        exec(mod.codigo_ollama(), {})  # noqa: S102
    assert salida.getvalue().strip() == "win1 ausente win3 presente"


def test_uso(mod, capsys):
    assert mod.main([]) == 2
    assert "uso:" in capsys.readouterr().out
