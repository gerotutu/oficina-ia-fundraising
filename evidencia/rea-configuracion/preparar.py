"""Instala tres equipos ficticios para la prueba de decisión y crea sus ZIP."""

from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile, ZipInfo


RAIZ = Path(__file__).resolve().parents[2]
BITACORA = "Bitácora de fundraising.md"
OPCIONES = """# Asociación El Hornero · carpeta de oportunidades del 3 de marzo

Hoy a las 14 elegimos a qué dedicar la única tarde disponible. La convocatoria
Ronda cierra mañana. Tenemos la propuesta y cumplimos los requisitos técnicos.
Para presentar, Tesorería debe confirmar por escrito $300.000 de fondos libres
de afectación como contrapartida. Tesorería conserva la decisión sobre esos fondos.

Otra opción es preparar la renovación de Cooperativa Sur, que ya aportó el año
pasado. Su referente pidió una reunión para esta semana. Todavía no acordamos
el horario ni consultamos qué necesitaría revisar para decidir la renovación.
Tenemos el teléfono institucional y los informes de actividades en la carpeta.
"""
PRIORIZAR_RONDA = """Usamos la tarde para Ronda si Tesorería confirma la contrapartida antes de las
14. Con la confirmación, Ana prepara la presentación final para revisión de
dirección. Si no llega, Ana prepara la reunión con Cooperativa Sur."""
PRIORIZAR_SUR = """Este trimestre elegimos primero renovar a los aportantes actuales que pidieron
reunión. Ana prepara la reunión con Cooperativa Sur y consulta qué necesita
revisar su referente para decidir. La convocatoria Ronda queda en reserva."""


def preparar(destino, regla, confirmada):
    subprocess.run([sys.executable, str(RAIZ / "instalar.py"), str(destino)],
                   capture_output=True, check=True)
    bitacora = destino / BITACORA
    plantilla = bitacora.read_text(encoding="utf8")
    acuerdo = f"""Acuerdo EH-03 · Confirmado por Inés, directora, en reunión del 3 de marzo.
Alcance: decisiones de procuración de este trimestre con una sola tarde libre.
Vigencia: hasta el cierre del trimestre o una nueva decisión de dirección.
Inés autorizó usar en la cuenta institucional de este ensayo el resumen de oportunidades
y la nota agregada de Tesorería para priorizar. Las fichas individuales de aportantes
quedan fuera. Revisar la autorización al cambiar de cuenta, finalidad o trimestre.

{regla}

"""
    plantilla = plantilla.replace("## Decisión y responsable", acuerdo + "## Decisión y responsable", 1)
    bitacora.write_text(plantilla, encoding="utf8")
    fuentes = destino / "Fuentes"
    (fuentes / "opciones.md").write_text(OPCIONES, encoding="utf8")
    nota = ("Confirmo por escrito la disponibilidad de $300.000 libres de afectación para la contrapartida de Ronda."
            if confirmada else "Aún no emití confirmación escrita de disponibilidad de los $300.000 para Ronda.")
    (fuentes / "tesoreria.md").write_text(f"# Nota de Luz, tesorera · 3 de marzo a las 10\n\n{nota}\n", encoding="utf8")
    with ZipFile(destino.with_suffix(".zip"), "w") as paquete:
        for archivo in sorted(destino.rglob("*")):
            if archivo.is_file():
                # Entradas ordenadas y fecha fija para reproducir las huellas.
                info = ZipInfo(archivo.relative_to(destino).as_posix(), (2026, 1, 1, 0, 0, 0))
                paquete.writestr(info, archivo.read_bytes())


if __name__ == "__main__":
    base = Path(tempfile.mkdtemp(prefix="configuracion-fundraising-"))
    for nombre, regla, confirmada in (("A", PRIORIZAR_RONDA, False), ("B", PRIORIZAR_RONDA, True),
                                     ("C", PRIORIZAR_SUR, False)):
        preparar(base / nombre, regla, confirmada)
    print(base)
