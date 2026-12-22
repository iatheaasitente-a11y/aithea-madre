"""P95: el anexo de voz de Hermes solo añade la URL local y la red interna de voz (sin secretos ni puertos)."""
import re
import unittest
from pathlib import Path

CARPETA = Path(__file__).resolve().parents[1] / "bots" / "bruno"


class TestVozHermes(unittest.TestCase):
    def setUp(self):
        self.voz = (CARPETA / "docker-compose.voz.yml").read_text(encoding="utf-8")
        self.base = (CARPETA / "docker-compose.yml").read_text(encoding="utf-8")

    def test_solo_url_local_y_red_interna(self):
        self.assertIn("HEIMDALL_VOZ_URL: http://voz:8770", self.voz)
        self.assertIn("name: aithea_voz", self.voz)
        self.assertIn("external: true", self.voz)
        self.assertIn("- hermes_bruno_red", self.voz)            # no pierde su red propia

    def test_sin_puertos_ni_secretos(self):
        cuerpo = "\n".join(linea for linea in self.voz.splitlines() if not linea.lstrip().startswith("#"))
        for prohibido in ("ports:", "TOKEN", "CHAT_ID", "USUARIO_ID", "env_file", "volumes:"):
            self.assertNotIn(prohibido, cuerpo)
        self.assertIsNone(re.search(r"\d{6,}", cuerpo))              # ni IDs de Telegram ni nada parecido

    def test_la_base_no_cambia_y_sigue_aislada(self):
        self.assertNotIn("aithea_voz", self.base)
        self.assertNotIn("HEIMDALL_VOZ_URL", self.base)
        self.assertIn("hermes_bruno_red", self.base)


if __name__ == "__main__":
    unittest.main()
