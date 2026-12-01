"""Pruebas con carpetas ficticias. Ejecutar con python evidencia/prueba-instalacion.py."""

import os
from pathlib import Path
import shutil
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
        esperados = {"Sistema operativo para fundraisers", "Fuentes", "Entregables", "Bitácora de fundraising.md", "AGENTS.md", "CLAUDE.md"}
        self.assertEqual({p.name for p in self.destino.iterdir()}, esperados)
        equipo = self.destino / "Bitácora de fundraising.md"
        metodo = self.destino / "Sistema operativo para fundraisers" / "metodo.md"
        guia = self.destino / "Sistema operativo para fundraisers" / "LEEME.md"
        self.assertEqual(metodo.read_bytes(), (RAIZ / "PROMPT.md").read_bytes())
        self.assertIn("Fuentes/", guia.read_text(encoding="utf8"))
        self.assertIn("primer control", equipo.read_text(encoding="utf8"))
        self.assertIn("## Acuerdo de trabajo del equipo", equipo.read_text(encoding="utf8"))
        equipo.write_bytes(b"El equipo eligio la conciliacion.")
        entradas = [self.destino / nombre for nombre in ("AGENTS.md", "CLAUDE.md")]
        for entrada in entradas:
            self.assertIn("Acuerdo de trabajo del equipo", entrada.read_text(encoding="utf8"))
            self.assertIn("Sistema operativo para fundraisers/metodo.md", entrada.read_text(encoding="utf8"))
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
        self.assertEqual({p.name for p in self.destino.iterdir()}, {"Actas", "Sistema operativo para fundraisers"})
        self.assertEqual(bitacora.read_bytes(), b"Un acta privada.")
        self.assertIn("bitácora vigente", (self.destino / "Sistema operativo para fundraisers" / "LEEME.md").read_text(encoding="utf8"))

    def test_conflicto_se_detecta_antes_de_modificar(self):
        kit = self.destino / "Sistema operativo para fundraisers"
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

    def test_identidad_del_remoto_con_archivos_renombrados(self):
        for i, url in enumerate(("https://github.com/gerotutu/sistema-operativo-para-fundraisers.git",
                                 "git@github.com:gerotutu/oficina-ia-fundraising.git",
                                 "ssh://git@github.com:22/gerotutu/sistema-operativo-para-fundraisers")):
            with self.subTest(url=url):
                raiz = self.base / f"checkout-{i}"
                admin = raiz / ".git"
                admin.mkdir(parents=True)
                (admin / "config").write_text(f'[remote "upstream"]\n url = {url}\n', encoding="utf8")
                privado = raiz / "archivo-renombrado.txt"
                privado.write_bytes(b"Documento del equipo.")
                futuro = raiz / "Todavia inexistente" / "equipo"
                for destino in (raiz, futuro):
                    resultado = ejecutar(destino)
                    self.assertNotEqual(resultado.returncode, 0, resultado.stdout)
                    self.assertIn(b"checkout del kit", resultado.stderr)
                sin_git = subprocess.run([*COMANDO, str(futuro)], capture_output=True, env={**os.environ, "PATH": ""})
                self.assertIn(b"checkout del kit", sin_git.stderr)
                self.assertEqual({p.name for p in raiz.iterdir()}, {".git", privado.name})
                self.assertEqual(privado.read_bytes(), b"Documento del equipo.")

    def test_worktree_con_directorio_git_compartido(self):
        raiz = self.base / "checkout vinculado"
        raiz.mkdir()
        comun = self.base / "git compartido"
        admin = comun / "worktrees" / "equipo"
        admin.mkdir(parents=True)
        (comun / "objects").mkdir()
        (comun / "refs").mkdir()
        (comun / "HEAD").write_text("ref: refs/heads/main\n", encoding="ascii")
        (admin / "HEAD").write_text("ref: refs/heads/equipo\n", encoding="ascii")
        (admin / "gitdir").write_text(str(raiz / ".git") + "\n", encoding="utf8")
        (raiz / ".git").write_text("gitdir: ../git compartido/worktrees/equipo\n", encoding="utf8")
        (admin / "commondir").write_text("../..\n", encoding="utf8")
        config = comun / "config"
        config.write_text('[remote "origin"]\n url = git@github.com:gerotutu/sistema-operativo-para-fundraisers.git\n',
                          encoding="utf8")
        for destino in (raiz, raiz / "un equipo"):
            resultado = ejecutar(destino)
            self.assertNotEqual(resultado.returncode, 0)
            self.assertIn(b"checkout del kit", resultado.stderr)
        self.assertEqual(list(raiz.iterdir()), [raiz / ".git"])
        # Un repositorio ajeno de nombre parecido sigue siendo un destino válido.
        config.write_text('[remote "origin"]\n url = https://github.com/otra-organizacion/sistema-operativo-para-fundraisers.git\n',
                          encoding="utf8")
        resultado = ejecutar(raiz)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual({p.name for p in raiz.iterdir()}, {".git", "Sistema operativo para fundraisers"})

    @unittest.skipUnless(shutil.which("git"), "Requiere el historial del kit para comprobar un fork por ascendencia.")
    def test_fork_con_remoto_local_y_sin_centinelas(self):
        objetos = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-path", "objects"],
                                 cwd=RAIZ, capture_output=True, text=True)
        if objetos.returncode:
            self.skipTest("La prueba de ascendencia necesita los objetos Git del kit.")
        admin = self.destino / ".git"
        (admin / "objects" / "info").mkdir(parents=True)
        (admin / "refs").mkdir()
        (admin / "objects" / "info" / "alternates").write_bytes(objetos.stdout.strip().encode("utf8") + b"\n")
        (admin / "HEAD").write_text("d8abeb159cb387a3525ab41c32a44eb6c72b9dcf\n", encoding="ascii")
        (admin / "config").write_text('[remote "origin"]\n url = ../un-fork-local\n', encoding="ascii")
        resultado = ejecutar(self.destino / "equipo")
        self.assertNotEqual(resultado.returncode, 0)
        self.assertIn(b"checkout del kit", resultado.stderr)
        self.assertEqual(list(self.destino.iterdir()), [admin])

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
        self.assertEqual({p.name for p in self.destino.iterdir()}, {".git", "Sistema operativo para fundraisers"})

    def test_reintento_de_alta_incompleta_y_bitacora_reubicada(self):
        self.instalar()
        metodo = self.destino / "Sistema operativo para fundraisers" / "metodo.md"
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
        self.assertIn("Fuentes/", (self.destino / "Sistema operativo para fundraisers" / "LEEME.md").read_text(encoding="utf8"))
        self.assertTrue((self.destino / "Bitácora de fundraising.md").is_file())

    def test_reintento_completa_entradas_y_preserva_una_regla_del_equipo(self):
        self.instalar()
        codex = self.destino / "AGENTS.md"
        claude = self.destino / "CLAUDE.md"
        codex.write_bytes(b"Instrucciones propias de las voluntarias.")
        claude.unlink()
        resultado = ejecutar(self.destino)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertIn(b"Sistema operativo para fundraisers/metodo.md", resultado.stdout)
        self.assertEqual(codex.read_bytes(), b"Instrucciones propias de las voluntarias.")
        self.assertIn("Sistema operativo para fundraisers/LEEME.md", claude.read_text(encoding="utf8"))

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
        self.assertIn(b"Sistema operativo para fundraisers/metodo.md", alta.stdout)

    def test_carpeta_nueva_dentro_de_otro_repo(self):
        (self.base / ".git").mkdir()
        resultado = ejecutar(self.destino)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertFalse((self.destino / "CLAUDE.md").exists())
        self.assertFalse((self.destino / "AGENTS.md").exists())
        self.assertIn(b"Sistema operativo para fundraisers/metodo.md", resultado.stdout)

    def test_ambos_nombres_requieren_resolver_la_colision(self):
        self.instalar()
        segundo = self.destino / "Oficina IA"
        segundo.mkdir()
        (segundo / "metodo.md").write_bytes(b"Copia del equipo.")
        antes = {p: p.read_bytes() for p in self.destino.rglob("*") if p.is_file()}
        resultado = ejecutar(self.destino)
        self.assertNotEqual(resultado.returncode, 0)
        self.assertIn(b"Existen", resultado.stderr)
        self.assertEqual({p: p.read_bytes() for p in self.destino.rglob("*") if p.is_file()}, antes)

    @unittest.skipUnless(shutil.which("git"), "Requiere Git para ejecutar los instaladores históricos.")
    def test_compatibilidad_con_instalaciones_publicadas(self):
        for revision in ("7d1d1e8", "28d64a4", "eb6a9c6"):
            with self.subTest(revision=revision):
                antiguo = self.base / ("kit-" + revision)
                antiguo.mkdir()
                for nombre in ("instalar.py", "PROMPT.md"):
                    fuente = subprocess.run(["git", "show", revision + ":" + nombre], cwd=RAIZ, capture_output=True)
                    if fuente.returncode:
                        self.skipTest("El checkout de prueba necesita las revisiones históricas.")
                    (antiguo / nombre).write_bytes(fuente.stdout)
                destino = self.base / ("equipo-" + revision)
                subprocess.run([sys.executable, str(antiguo / "instalar.py"), str(destino)],
                               check=True, capture_output=True)
                (destino / "Bitácora de fundraising.md").write_bytes(b"Acuerdos vigentes del equipo.")
                carpeta_kit = "Sistema operativo para fundraisers" if revision == "eb6a9c6" else "Oficina IA"
                metodo = destino / carpeta_kit / "metodo.md"
                antes = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in destino.rglob("*") if p.is_file()}
                resultado = ejecutar(destino)
                self.assertEqual(resultado.returncode, 0, resultado.stderr)
                otro_nombre = "Oficina IA" if revision == "eb6a9c6" else "Sistema operativo para fundraisers"
                self.assertFalse((destino / otro_nombre).exists())
                self.assertEqual({p: (p.read_bytes(), p.stat().st_mtime_ns) for p in antes}, antes)
                for nombre in ("AGENTS.md", "CLAUDE.md"):
                    self.assertIn(carpeta_kit + "/metodo.md", (destino / nombre).read_text(encoding="utf8"))
                actualizar = [*COMANDO, "--actualizar-metodo", str(destino)]
                resultado = subprocess.run(actualizar, capture_output=True)
                self.assertEqual(resultado.returncode, 0, resultado.stderr)
                self.assertEqual(metodo.read_bytes(), (RAIZ / "PROMPT.md").read_bytes())
                if revision == "eb6a9c6":
                    self.assertIn("Acuerdo de trabajo del equipo", metodo.read_text(encoding="utf8"))
                    for nombre in ("AGENTS.md", "CLAUDE.md"):
                        self.assertIn(carpeta_kit + "/metodo.md", (destino / nombre).read_text(encoding="utf8"))
                for p, estado in antes.items():
                    if p != metodo:
                        self.assertEqual((p.read_bytes(), p.stat().st_mtime_ns), estado)
                metodo.write_bytes(b"Nuestro metodo local editado.")
                self.assertNotEqual(subprocess.run(actualizar, capture_output=True).returncode, 0)
                self.assertEqual(metodo.read_bytes(), b"Nuestro metodo local editado.")


if __name__ == "__main__":
    unittest.main(verbosity=2)
