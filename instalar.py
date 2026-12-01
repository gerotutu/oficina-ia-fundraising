"""Instala el método de la oficina en una carpeta privada. Requiere Python 3.8+."""

import argparse
import os
from pathlib import Path
import stat
import tempfile


REPO = Path(__file__).resolve().parent
NOMBRE_BITACORA = "Bitácora de fundraising.md"
GUIA = """# Tu oficina de procuración

Abrí esta carpeta en tu asistente y pedile: «Leé Oficina IA/metodo.md y arranquemos».
El método contiene las cuatro instrucciones de trabajo. Vos elegís la oportunidad,
corregís la evidencia y decidís qué pieza encargar.

"""
GUIA_NUEVA = GUIA + """La bitácora inicial está en `Bitácora de fundraising.md`. Las fuentes van
en `Fuentes/` y los borradores en `Entregables/`. Al retomar, abrí la bitácora
vigente y comprobá la pieza que vas a usar. Si moviste algo, indicá su ubicación.
"""
GUIA_EXISTENTE = GUIA + """Esta carpeta ya tenía materiales o una estructura propia. En el primer
intercambio, recorran juntos lo que ya existe. Indicá dónde están las fuentes,
cuál es la bitácora vigente y dónde guardar las piezas. Si hace falta crear una
bitácora, acuerden antes su nombre y ubicación. Registrá las rutas que eligieron.
"""
BITACORA = """# Bitácora de fundraising

Estado inicial · Falta elegir la primera decisión con el equipo.

## Decisión y responsable

## Fuentes, voces y correcciones

## Oportunidad elegida y encargo

## Accesos acordados, pieza y próxima acción

Al confirmar el primer control, registrá fecha, ID de trabajo, revisión y qué
decidió la persona. Usá rutas relativas o enlaces para volver a abrir las fuentes.
"""


def tipo(ruta):
    """Distingue una ubicación ausente de un enlace, incluso roto o de Windows."""
    try:
        info = ruta.lstat()
    except FileNotFoundError:
        return None
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError(f"Hay un enlace o punto de reanálisis en {ruta}. Elegí una ruta directa.")
    if stat.S_ISDIR(info.st_mode):
        return "carpeta"
    if stat.S_ISREG(info.st_mode):
        return "archivo"
    raise ValueError(f"El tipo de archivo en {ruta} requiere revisión.")


def revisar_archivo(ruta, esperado):
    clase = tipo(ruta)
    if clase is None:
        return False
    if clase != "archivo" or ruta.read_bytes() != esperado:
        raise ValueError(f"Conflicto en {ruta}. Revisá tu versión y la del kit antes de continuar.")
    return True


def guardar_nuevo(ruta, contenido):
    if revisar_archivo(ruta, contenido):
        return
    # Publica el archivo completo sin reemplazar un archivo creado por otra sesión.
    with tempfile.NamedTemporaryFile(dir=ruta.parent, delete=False) as temporal:
        borrador = Path(temporal.name)
        try:
            temporal.write(contenido)
        except BaseException:
            temporal.close()
            borrador.unlink()
            raise
    try:
        try:
            if os.name == "nt":
                os.rename(borrador, ruta)
            else:
                os.link(borrador, ruta)
        except FileExistsError:
            revisar_archivo(ruta, contenido)
    finally:
        if borrador.exists():
            borrador.unlink()


def instalar(argumento):
    indicada = Path(argumento).expanduser()
    if not str(argumento).strip() or ".." in indicada.parts:
        raise ValueError("Indicá una ruta directa a la carpeta privada de la oficina.")
    destino = Path(os.path.abspath(indicada))
    if destino == Path.home() or destino == REPO or destino in REPO.parents or REPO in destino.parents:
        raise ValueError("Elegí una carpeta privada específica, fuera del repositorio del método.")
    if destino == Path(destino.anchor) or ".git" in (parte.lower() for parte in destino.parts):
        raise ValueError("Elegí una carpeta de trabajo específica.")
    if os.name == "nt":
        reservada = getattr(os.path, "isreserved", lambda nombre: Path(nombre).is_reserved())
        if destino.drive.startswith("\\\\") or any(reservada(p) or ":" in p for p in destino.parts[1:]):
            raise ValueError("Elegí una carpeta local con un nombre de directorio válido.")
    for ruta in [*reversed(destino.parents), destino]:
        if tipo(ruta) == "archivo":
            raise ValueError(f"Se esperaba una carpeta en {ruta}.")

    originales = list(destino.iterdir()) if destino.is_dir() else []
    kit = destino / "Oficina IA"
    if tipo(kit) == "archivo":
        raise ValueError(f"Conflicto en {kit}. Se necesita una carpeta para el método.")
    metodo = kit / "metodo.md"
    leeme = kit / "LEEME.md"
    contenido = (REPO / "PROMPT.md").read_bytes()
    revisar_archivo(metodo, contenido)
    guias = [GUIA_NUEVA.encode(), GUIA_EXISTENTE.encode()]
    clase_guia = tipo(leeme)
    if clase_guia is not None:
        if clase_guia != "archivo":
            raise ValueError(f"Se esperaba un archivo en {leeme}.")
        guia = leeme.read_bytes()
        if guia not in guias:
            raise ValueError(f"Conflicto en {leeme}. Conservá tu guía y revisá las diferencias.")
    else:
        guia = guias[0] if not originales else guias[1]

    destino.mkdir(parents=True, exist_ok=True)
    kit.mkdir(exist_ok=True)
    # Un traspaso posterior puede haber cambiado los nombres que usa el equipo.
    # Sólo el alta en una carpeta vacía crea materiales del fundraiser.
    if not originales:
        for nombre in ("Fuentes", "Entregables"):
            ruta = destino / nombre
            if tipo(ruta) == "archivo":
                raise ValueError(f"Conflicto en {ruta}.")
            ruta.mkdir(exist_ok=True)
        guardar_nuevo(destino / NOMBRE_BITACORA, BITACORA.encode())
    guardar_nuevo(metodo, contenido)
    guardar_nuevo(leeme, guia)
    return leeme


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destino", metavar="DESTINO", help="Carpeta privada de tu oficina")
    try:
        guia = instalar(parser.parse_args().destino)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Instalación detenida. {error}\n")
    print(f"Oficina preparada. Abrí {guia}")


if __name__ == "__main__":
    main()
