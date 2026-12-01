"""Pruebas con carpetas ficticias. Ejecutar con python evidencia/prueba-instalacion.py."""

import os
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
        esperados = {"Oficina IA", "Fuentes", "Entregables", "Bitácora de fundraising.md", "AGENTS.md", "CLAUDE.md"}
        self.assertEqual({p.name for p in self.destino.iterdir()}, esperados)
        equipo = self.destino / "Bitácora de fundraising.md"
        metodo = self.destino / "Oficina IA" / "metodo.md"
        guia = self.destino / "Oficina IA" / "LEEME.md"
        self.assertEqual(metodo.read_bytes(), (RAIZ / "PROMPT.md").read_bytes())
        self.assertIn("Fuentes/", guia.read_text(encoding="utf8"))
        self.assertIn("primer control", equipo.read_text(encoding="utf8"))
        equipo.write_bytes(b"El equipo eligio la conciliacion.")
        entradas = [self.destino / nombre for nombre in ("AGENTS.md", "CLAUDE.md")]
        for entrada in entradas:
            self.assertIn("Oficina IA/metodo.md", entrada.read_text(encoding="utf8"))
            self.assertIn("bitácora vigente", entrada.read_text(encoding="utf8"))
        fechas = {p: p.stat().st_mtime_ns for p in (equipo, metodo, guia, *entradas)}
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
        clon = self.base / "Otro checkout"
        (clon / ".git").mkdir(parents=True)
        (clon / "PROMPT.md").touch()
        muestra = clon / "evidencia" / "rea" / "fixture" / "reanudar.js"
        muestra.parent.mkdir(parents=True)
        muestra.touch()
        sistema = Path(os.environ["SystemRoot"]) if os.name == "nt" else Path("/etc")
        for ruta in [Path(self.base.anchor), RAIZ, RAIZ / "oficina-privada", self.base / ".." / "oficina", clon, sistema]:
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

    def test_carpetas_de_sesion_y_repo_preexistente(self):
        for cliente in (".claude", ".codex"):
            carpeta = self.base / cliente[1:]
            (carpeta / cliente).mkdir(parents=True)
            privado = carpeta / cliente / "preferencias.txt"
            privado.write_bytes(b"datos del cliente local")
            self.assertEqual(ejecutar(carpeta).returncode, 0)
            self.assertTrue((carpeta / "Bitácora de fundraising.md").is_file())
            self.assertEqual(privado.read_bytes(), b"datos del cliente local")
        (self.destino / ".git").mkdir(parents=True)
        self.instalar()
        self.assertEqual({p.name for p in self.destino.iterdir()}, {".git", "Oficina IA"})

    def test_reintento_de_alta_incompleta_y_bitacora_reubicada(self):
        self.instalar()
        metodo = self.destino / "Oficina IA" / "metodo.md"
        bitacora = self.destino / "Bitácora de fundraising.md"
        metodo.unlink()
        bitacora.unlink()
        (self.destino / "Entregables").rmdir()
        self.instalar()
        self.assertTrue(bitacora.is_file())
        self.assertTrue((self.destino / "Entregables").is_dir())
        bitacora.rename(self.destino / "Acuerdos.md")
        self.instalar()
        self.assertFalse(bitacora.exists())

    def test_altas_concurrentes(self):
        procesos = [subprocess.Popen([*COMANDO, str(self.destino)], stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE) for _ in range(4)]
        for proceso in procesos:
            _, error = proceso.communicate(timeout=25)
            self.assertEqual(proceso.returncode, 0, error)
        self.assertIn("Fuentes/", (self.destino / "Oficina IA" / "LEEME.md").read_text(encoding="utf8"))
        self.assertTrue((self.destino / "Bitácora de fundraising.md").is_file())

    def test_reintento_completa_entradas_y_preserva_una_regla_del_equipo(self):
        self.instalar()
        codex = self.destino / "AGENTS.md"
        claude = self.destino / "CLAUDE.md"
        codex.write_bytes(b"Instrucciones propias de las voluntarias.")
        claude.unlink()
        resultado = ejecutar(self.destino)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertIn(b"Oficina IA/metodo.md", resultado.stdout)
        self.assertEqual(codex.read_bytes(), b"Instrucciones propias de las voluntarias.")
        self.assertIn("Oficina IA/LEEME.md", claude.read_text(encoding="utf8"))

    def test_reglas_en_estructura_previa_solo_si_la_persona_elige(self):
        self.destino.mkdir()
        claude = self.destino / "CLAUDE.md"
        claude.write_bytes(b"Regla anterior del equipo.")
        self.instalar()
        self.assertFalse((self.destino / "AGENTS.md").exists())
        alta = subprocess.run([*COMANDO, "--entradas-locales", str(self.destino)], capture_output=True)
        self.assertEqual(alta.returncode, 0, alta.stderr)
        self.assertEqual(claude.read_bytes(), b"Regla anterior del equipo.")
        self.assertTrue((self.destino / "AGENTS.md").exists())
        self.assertIn(b"Oficina IA/metodo.md", alta.stdout)

    def test_carpeta_nueva_dentro_de_otro_repo(self):
        (self.base / ".git").mkdir()
        resultado = ejecutar(self.destino)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertFalse((self.destino / "CLAUDE.md").exists())
        self.assertFalse((self.destino / "AGENTS.md").exists())
        self.assertIn(b"Oficina IA/metodo.md", resultado.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
