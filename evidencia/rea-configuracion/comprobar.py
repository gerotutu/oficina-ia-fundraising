"""Contrasta tres inventarios de REA y exige que cambie solo el insumo previsto."""

import json
from pathlib import Path
import sys


def huellas(informe):
    evidencia = json.loads(informe.read_text(encoding="utf-8-sig"))
    inventario = next(p for p in evidencia["normalized_result"]["substeps"] if p["operation"] == "inventory_artifact")
    if inventario["status"] != "completed":
        raise ValueError("El inventario de REA está incompleto.")
    grafo = inventario["evidence"]["normalized_result"]
    if grafo["integrity_contradictions"]:
        raise ValueError("REA detectó una contradicción de integridad.")
    nodos = {n["artifact_id"]: n["sha256"] for n in grafo["nodes"]}
    resultado = {}
    for archivo in grafo["occurrences"]:
        if archivo["artifact_kind"] == "container" or archivo["entry_kind"] != "file":
            continue
        if archivo["hash_status"] != "verified":
            raise ValueError(f"Huella sin verificar en {archivo['logical_path']}")
        resultado[archivo["logical_path"]] = nodos[archivo["artifact_id"]]
    return resultado


def comprobar(directorio):
    base = huellas(directorio / "A.json")
    requeridos = {"AGENTS.md", "CLAUDE.md", "Sistema operativo para fundraisers/metodo.md",
                  "Sistema operativo para fundraisers/LEEME.md", "Bitácora de fundraising.md",
                  "Fuentes/opciones.md", "Fuentes/tesoreria.md"}
    if set(base) != requeridos:
        raise AssertionError(f"Inventario inesperado en A: {sorted(base)}")
    for caso, esperado in (("B", "Fuentes/tesoreria.md"), ("C", "Bitácora de fundraising.md")):
        otro = huellas(directorio / (caso + ".json"))
        if base.keys() != otro.keys():
            raise AssertionError(f"El conjunto de archivos de {caso} difiere del de A.")
        diferencias = [nombre for nombre in base if base[nombre] != otro[nombre]]
        if diferencias != [esperado]:
            raise AssertionError(f"Diferencias inesperadas entre A y {caso}: {diferencias}")
        print(f"A/{caso}: {len(base)} archivos, un único cambio en {esperado}.")


if __name__ == "__main__":
    comprobar(Path(sys.argv[1]))
