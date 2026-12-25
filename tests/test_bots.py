"""Cada bot de aithea-madre cumple la caja aislada estándar (docs/ROADMAP.md).

python -m unittest discover -s tests -v       (usa PyYAML si está; si no, se salta)"""
import re
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
COMPOSES = sorted((RAIZ / "bots").glob("*/docker-compose.yml")) + [RAIZ / "plantilla-bot" / "docker-compose.yml"]

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None


@unittest.skipUnless(yaml, "sin PyYAML")
class TestCajaAislada(unittest.TestCase):
    def test_hay_bots(self):
        self.assertIn("bruno", [c.parent.name for c in COMPOSES])
        self.assertIn("plantilla-bot", [c.parent.name for c in COMPOSES])

    def test_cada_servicio_es_una_caja_cerrada(self):
        for compose in COMPOSES:
            datos = yaml.safe_load(compose.read_text(encoding="utf-8"))
            for nombre, s in datos["services"].items():
                with self.subTest(bot=compose.parent.name, servicio=nombre):
                    self.assertTrue(s.get("read_only"))
                    self.assertIn("ALL", s.get("cap_drop", []))
                    self.assertIn("no-new-privileges:true", s.get("security_opt", []))
                    self.assertNotIn(str(s.get("user", "0")).split(":")[0], ("0", "root"))
                    self.assertNotIn("ports", s)
                    self.assertNotIn("privileged", s)
                    for limite in ("mem_limit", "cpus", "pids_limit"):
                        self.assertIn(limite, s)
                    self.assertTrue(s.get("networks"), "red propia")

    def test_secretos_fuera_del_repo(self):
        for compose in COMPOSES:
            datos = yaml.safe_load(compose.read_text(encoding="utf-8"))
            for s in datos["services"].values():
                with self.subTest(bot=compose.parent.name):
                    for env in s.get("env_file", []):
                        ruta = env["path"] if isinstance(env, dict) else env
                        self.assertTrue(ruta.startswith("C:/oficina/secretos/"), ruta)
                    for valor in (s.get("environment") or {}).values():
                        self.assertNotRegex(str(valor), r"\d{8,}:[A-Za-z0-9_-]{30,}")   # forma de un token

    def test_no_comparte_datos_con_heimdall_de_thea(self):
        for compose in COMPOSES:
            texto = re.sub(r"#.*", "", compose.read_text(encoding="utf-8"))     # sin comentarios
            datos = yaml.safe_load(texto)
            with self.subTest(bot=compose.parent.name):
                self.assertNotIn("heimdall-datos", texto)
                self.assertNotIn("win1_default", texto)
                self.assertNotIn("aithea_voz", texto)          # P101: el anexo de voz no se activa en los bots
                for red in (datos.get("networks") or {}).values():
                    self.assertFalse(red.get("external"))      # ninguna red ajena: cada bot, la suya
                for nombre, volumen in (datos.get("volumes") or {}).items():
                    if isinstance(volumen, dict) and volumen.get("external"):
                        self.assertEqual(nombre, "metricas-bots")
                        self.assertEqual(volumen.get("name"), "win1_metricas-bots")
                for servicio in (datos.get("services") or {}).values():
                    for montaje in servicio.get("volumes") or []:
                        if isinstance(montaje, dict) and montaje.get("source") == "metricas-bots":
                            self.assertEqual(montaje.get("target"), "/metricas/hermes")
                            self.assertEqual((montaje.get("volume") or {}).get("subpath"), "hermes")
                        elif isinstance(montaje, str):
                            self.assertNotIn("metricas-bots:/metricas", montaje)


class TestEjemplosSinValores(unittest.TestCase):
    def test_env_example_vacios(self):
        for ejemplo in [*(RAIZ / "bots").glob("*/*.env.example"), *(RAIZ / "plantilla-bot").glob("*.env.example")]:
            for linea in ejemplo.read_text(encoding="utf-8").splitlines():
                if linea.strip() and not linea.lstrip().startswith("#"):
                    with self.subTest(fichero=ejemplo.name, linea=linea.split("=")[0]):
                        clave, _, valor = linea.partition("=")
                        if clave.strip() in ("TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID", "HEIMDALL_USUARIO_ID"):
                            self.assertEqual(valor.strip(), "")


if __name__ == "__main__":
    unittest.main()
