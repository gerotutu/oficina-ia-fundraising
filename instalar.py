"""Instala el Sistema operativo para fundraisers en una carpeta privada. Requiere Python 3.8+."""

import argparse
from contextlib import contextmanager
import hashlib
import os
from pathlib import Path
import stat
import tempfile


REPO = Path(__file__).resolve().parent
PRODUCTO = "Sistema operativo para fundraisers"
KIT_ANTERIOR = "Oficina IA"
NOMBRE_BITACORA = "Bitácora de fundraising.md"
ENTRADAS = ("AGENTS.md", "CLAUDE.md")
REFERENCIA = f"""# {PRODUCTO}

Cuando la persona diga «Abrí mi sistema operativo para fundraisers» o «abrí mi sistema»,
o quiera empezar o retomar un encargo de fundraising, abrí `{PRODUCTO}/metodo.md` y
`{PRODUCTO}/LEEME.md` antes de responder.
Seguí el método y leé la bitácora vigente indicada por la guía o por la persona.
"""
REFERENCIA_ANTERIOR = """# Oficina privada de procuración de fondos

Cuando la persona diga «abrí mi oficina», quiera empezar o retomar un encargo de
fundraising, abrí `Oficina IA/metodo.md` y `Oficina IA/LEEME.md` antes de responder.
Seguí el método y leé la bitácora vigente indicada por la guía o por la persona.
"""
METODOS_ANTERIORES = {
    "f42520ee375636ec39393a5a26a95a911670a8ae5cfc6b3f4655dc9e69529cb9",  # 7d1d1e8
    "de7fd4f0a460df2fd88508d647158ff961ef1766a91f18cde86fbdcb775bee2d",  # 28d64a4
}
GUIA = f"""# {PRODUCTO}

Abrí esta carpeta en tu asistente y pedile: «Abrí mi sistema operativo para fundraisers».
También podés pedirle que lea `{PRODUCTO}/metodo.md`.
El método contiene las cuatro instrucciones de trabajo. Vos elegís la oportunidad,
corregís la evidencia y decidís qué pieza encargar.

"""
GUIA_ANTERIOR = """# Tu oficina de procuración

Abrí esta carpeta en tu asistente y pedile: «Leé Oficina IA/metodo.md y arranquemos».
El método contiene las cuatro instrucciones de trabajo. Vos elegís la oportunidad,
corregís la evidencia y decidís qué pieza encargar.

"""
GUIA_NUEVA = """La bitácora inicial está en `Bitácora de fundraising.md`. Las fuentes van
en `Fuentes/` y los borradores en `Entregables/`. Al retomar, abrí la bitácora
vigente y comprobá la pieza que vas a usar. Si moviste algo, indicá su ubicación.
"""
GUIA_EXISTENTE = """Esta carpeta ya tenía materiales o una estructura propia. En el primer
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


@contextmanager
def turno_de_instalacion(destino):
    """Los procesos del mismo usuario comparten un bloqueo liberado por el sistema operativo."""
    identidad = os.path.normcase(str(destino)).encode("utf8")
    marca = Path(tempfile.gettempdir()) / ("oficina-ia-" + hashlib.sha256(identidad).hexdigest() + ".lock")
    if tipo(marca) == "carpeta":
        raise ValueError(f"No se pudo reservar un turno de instalación en {marca}.")
    flags = os.O_RDWR | os.O_CREAT | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(marca, flags, 0o600)
    try:
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(fd, msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)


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


def instalar_referencias(destino, contenido, apertura):
    for nombre in ENTRADAS:
        ruta = destino / nombre
        try:
            info = ruta.lstat()
        except FileNotFoundError:
            guardar_nuevo(ruta, contenido)
            continue
        if (not getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
                and stat.S_ISREG(info.st_mode) and info.st_size == len(contenido)
                and ruta.read_bytes() == contenido):
            continue
        print(f"Se conservó {nombre}. {apertura}")


def instalar(argumento, entradas_locales=False):
    indicada = Path(argumento).expanduser()
    if not str(argumento).strip() or ".." in indicada.parts:
        raise ValueError("Indicá una ruta directa a la carpeta privada del equipo.")
    destino = Path(os.path.abspath(indicada))
    if destino == Path.home() or destino == REPO or destino in REPO.parents or REPO in destino.parents:
        raise ValueError("Elegí una carpeta privada específica, fuera del repositorio del método.")
    if destino == Path(destino.anchor) or ".git" in (parte.lower() for parte in destino.parts):
        raise ValueError("Elegí una carpeta de trabajo específica.")
    if os.name == "nt":
        reservada = getattr(os.path, "isreserved", lambda nombre: Path(nombre).is_reserved())
        if destino.drive.startswith("\\\\") or any(reservada(p) or ":" in p for p in destino.parts[1:]):
            raise ValueError("Elegí una carpeta local con un nombre de directorio válido.")
        sistema = [Path(os.environ[k]) for k in ("SystemRoot", "ProgramFiles", "ProgramFiles(x86)", "ProgramData")
                   if os.environ.get(k)]
    else:
        sistema = [Path(p) for p in ("/bin", "/boot", "/dev", "/etc", "/proc", "/sbin", "/sys", "/usr", "/System")]
    if any(destino == p or p in destino.parents for p in sistema):
        raise ValueError("La carpeta de trabajo tiene que estar fuera de los directorios del sistema.")
    for ruta in [*reversed(destino.parents), destino]:
        if tipo(ruta) == "archivo":
            raise ValueError(f"Se esperaba una carpeta en {ruta}.")
        if ((ruta / ".git").exists() and (ruta / "PROMPT.md").is_file()
                and (ruta / "evidencia" / "rea" / "fixture" / "reanudar.js").is_file()):
            raise ValueError("Esta ubicación parece un checkout del kit. Elegí la carpeta privada del equipo.")

    with turno_de_instalacion(destino):
        destino.mkdir(parents=True, exist_ok=True)
        return instalar_en_carpeta(destino, entradas_locales)


def instalar_en_carpeta(destino, entradas_locales):
    originales = [p for p in destino.iterdir() if p.name not in (".claude", ".codex") or tipo(p) != "carpeta"]
    kit = destino / PRODUCTO
    anterior = destino / KIT_ANTERIOR
    if tipo(anterior) is not None:
        if tipo(kit) is not None:
            raise ValueError(f"Existen {KIT_ANTERIOR} y {PRODUCTO}. Revisá cuál contiene el método vigente.")
        if tipo(anterior) != "carpeta" or not any(os.path.lexists(anterior / p) for p in ("LEEME.md", "metodo.md")):
            raise ValueError(f"La ubicación {anterior} ya existe y requiere identificar el método vigente.")
        kit = anterior
    if tipo(kit) == "archivo":
        raise ValueError(f"Conflicto en {kit}. Se necesita una carpeta para el método.")
    metodo = kit / "metodo.md"
    leeme = kit / "LEEME.md"
    contenido = (REPO / "PROMPT.md").read_bytes()
    encabezado = GUIA_ANTERIOR if kit == anterior else GUIA
    guias = [(encabezado + texto).encode() for texto in (GUIA_NUEVA, GUIA_EXISTENTE)]
    clase_guia = tipo(leeme)
    if clase_guia is not None:
        if clase_guia != "archivo":
            raise ValueError(f"Se esperaba un archivo en {leeme}.")
        guia = leeme.read_bytes()
        if guia not in guias:
            raise ValueError(f"Conflicto en {leeme}. Conservá tu guía y revisá las diferencias.")
    else:
        # El directorio vacío del kit puede quedar si se interrumpió su creación.
        solo_kit_vacio = originales == [kit] and not any(kit.iterdir())
        guia = guias[0] if not originales or solo_kit_vacio else guias[1]

    if clase_guia == "archivo" and tipo(metodo) == "archivo":
        instalado = metodo.read_bytes()
        if instalado != contenido and hashlib.sha256(instalado.replace(b"\r\n", b"\n")).hexdigest() in METODOS_ANTERIORES:
            print("Se conservó tu versión anterior del método. Podés comparar tu copia con PROMPT.md.")
            contenido = instalado
    metodo_completo = revisar_archivo(metodo, contenido)

    kit.mkdir(exist_ok=True)
    # La guía declara el modo de instalación. El método completo indica que el
    # alta terminó, incluso si la persona cambió luego la ubicación de la bitácora.
    guardar_nuevo(leeme, guia)
    if guia == guias[0] and not metodo_completo:
        bitacora = destino / NOMBRE_BITACORA
        if tipo(bitacora) == "carpeta":
            raise ValueError(f"Conflicto en {bitacora}.")
        admitidos = {kit, bitacora, destino / "Entregables", destino / "Fuentes", *(destino / n for n in ENTRADAS)}
        if not bitacora.exists() and any(p not in admitidos for p in originales):
            raise ValueError("Hay documentos nuevos desde el inicio del alta. Ubicá la bitácora antes de reintentar.")
        for nombre in ("Fuentes", "Entregables"):
            ruta = destino / nombre
            if tipo(ruta) == "archivo":
                raise ValueError(f"Conflicto en {ruta}.")
            ruta.mkdir(exist_ok=True)
        if not bitacora.exists():
            guardar_nuevo(bitacora, BITACORA.encode())
    guardar_nuevo(metodo, contenido)
    en_repo = any(os.path.lexists(ruta / ".git") for ruta in (destino, *destino.parents))
    apertura = f"En el chat de esta carpeta, escribí: «Leé {kit.name}/metodo.md y {kit.name}/LEEME.md y arranquemos»."
    if entradas_locales or (guia == guias[0] and not en_repo):
        referencia = REFERENCIA_ANTERIOR if kit == anterior else REFERENCIA
        instalar_referencias(destino, referencia.encode(), apertura)
    else:
        print(apertura)
    return leeme


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destino", metavar="DESTINO", help="Carpeta privada donde trabaja tu equipo")
    parser.add_argument("--entradas-locales", action="store_true",
                        help="Agregar AGENTS.md y CLAUDE.md en una carpeta preexistente que dedicás a fundraising.")
    try:
        opciones = parser.parse_args()
        guia = instalar(opciones.destino, opciones.entradas_locales)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Instalación detenida. {error}\n")
    print(f"{PRODUCTO} listo. Abrí {guia}")


if __name__ == "__main__":
    main()
