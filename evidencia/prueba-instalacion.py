"""Pruebas con carpetas ficticias. Ejecutar con python evidencia/prueba-instalacion.py."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


RAIZ = Path(__file__).resolve().parents[1]
COMANDO = [sys.executable, str(RAIZ / "instalar.py")]


def ejecutar(destino):
    return subprocess.run([*COMANDO, str(destino)], capture_output=True)


class Instalacion(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.base = Path(temporal.name)
        self.destino = self.base / "Oficina de prueba"

    def instalar(self):
        resultado = ejecutar(self.destino)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)

    def test_alta_y_reapertura_con_bitacora_editada(self):
        self.instalar()
        esperados = {"Oficina IA", "Fuentes", "Entregables", "Bitácora de fundraising.md"}
        self.assertEqual({p.name for p in self.destino.iterdir()}, esperados)
        equipo = self.destino / "Bitácora de fundraising.md"
        metodo = self.destino / "Oficina IA" / "metodo.md"
        guia = self.destino / "Oficina IA" / "LEEME.md"
        self.assertEqual(metodo.read_bytes(), (RAIZ / "PROMPT.md").read_bytes())
        self.assertIn("Fuentes/", guia.read_text(encoding="utf8"))
        self.assertIn("primer control", equipo.read_text(encoding="utf8"))
        equipo.write_bytes(b"El equipo eligio la conciliacion.")
        fechas = {p: p.stat().st_mtime_ns for p in (equipo, metodo, guia)}
        self.instalar()
        self.assertEqual({p: p.stat().st_mtime_ns for p in fechas}, fechas)
        self.assertEqual(equipo.read_bytes(), b"El equipo eligio la conciliacion.")

    def test_estructura_preexistente(self):
        self.destino.mkdir()
        (self.destino / "Actas").mkdir()
        bitacora = self.destino / "Actas" / "Acuerdos del equipo.md"
        bitacora.write_bytes(b"Un acta privada.")
        self.instalar()
        self.assertEqual({p.name for p in self.destino.iterdir()}, {"Actas", "Oficina IA"})
        self.assertEqual(bitacora.read_bytes(), b"Un acta privada.")
        self.assertIn("bitácora vigente", (self.destino / "Oficina IA" / "LEEME.md").read_text(encoding="utf8"))

    def test_conflicto_se_detecta_antes_de_modificar(self):
        kit = self.destino / "Oficina IA"
        kit.mkdir(parents=True)
        guia = kit / "LEEME.md"
        guia.write_bytes(b"Guia que ya usa el equipo.")
        self.assertNotEqual(ejecutar(self.destino).returncode, 0)
        self.assertEqual(list(kit.iterdir()), [guia])
        self.assertEqual(guia.read_bytes(), b"Guia que ya usa el equipo.")
        guia.unlink()
        metodo = kit / "metodo.md"
        metodo.write_bytes(b"Metodo personalizado.")
        self.assertNotEqual(ejecutar(self.destino).returncode, 0)
        self.assertEqual(list(kit.iterdir()), [metodo])
        self.assertEqual(metodo.read_bytes(), b"Metodo personalizado.")

    def test_destinos_peligrosos(self):
        for ruta in [Path(self.base.anchor), RAIZ, RAIZ / "oficina-privada", self.base / ".." / "oficina"]:
            with self.subTest(ruta=ruta):
                self.assertNotEqual(ejecutar(ruta).returncode, 0)

    def test_direccionamiento_por_enlace(self):
        fuera = self.base / "Otra carpeta"
        fuera.mkdir()
        try:
            self.destino.symlink_to(fuera, target_is_directory=True)
        except OSError:
            self.skipTest("El host no permite crear enlaces simbólicos.")
        self.assertNotEqual(ejecutar(self.destino / "proyecto").returncode, 0)
        self.assertEqual(list(fuera.iterdir()), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
