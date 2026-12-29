#!/usr/bin/env python3
"""Valida que todos los archivos .json de la raíz sean JSON válido."""
import glob
import json
import sys

errores = []
for archivo in sorted(glob.glob('*.json')):
    try:
        with open(archivo, encoding='utf-8') as fh:
            json.load(fh)
        print(f"OK   {archivo}")
    except Exception as e:
        errores.append(archivo)
        print(f"FAIL {archivo}: {e}")

if errores:
    print(f"\n{len(errores)} archivo(s) JSON inválido(s)")
    sys.exit(1)

print("\nTodos los JSON son válidos")
