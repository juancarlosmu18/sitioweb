#!/usr/bin/env python3
"""Verificación básica de balance de etiquetas estructurales en el HTML.

No es un validador HTML completo: revisa que las etiquetas que estructuran el
documento (div, section, main, nav, a, script, etc.) estén bien anidadas y
cerradas. Así detecta los cortes accidentales de HTML que rompen la página.
"""
import glob
import re
import sys

# Etiquetas cuyo balance se verifica.
STRUCTURAL = {
    'a', 'article', 'aside', 'button', 'details', 'div', 'figcaption',
    'figure', 'footer', 'form', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
    'header', 'iframe', 'label', 'main', 'nav', 'ol', 'picture', 'section',
    'select', 'script', 'span', 'summary', 'style', 'table', 'ul',
}

# Etiquetas vacías (no llevan cierre).
VOID = {
    'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
    'meta', 'param', 'source', 'track', 'wbr',
}

TAG_RE = re.compile(
    r'<!--.*?-->|<!doctype[^>]*>|<\s*(/?)\s*([a-zA-Z][a-zA-Z0-9-]*)\b[^>]*>',
    re.IGNORECASE | re.DOTALL,
)


def revisar(contenido):
    pila = []
    problemas = []
    for m in TAG_RE.finditer(contenido):
        if m.group(2) is None:
            # Coincidió un comentario o el doctype (alternativas sin grupos).
            continue
        cierre = m.group(1) == '/'
        nombre = m.group(2).lower()

        if nombre in VOID or m.group(0).rstrip().endswith('/>'):
            continue
        if nombre not in STRUCTURAL:
            continue

        if cierre:
            if not pila:
                problemas.append(f'cierre </{nombre}> sin apertura')
                continue
            if pila[-1] == nombre:
                pila.pop()
            elif nombre in pila:
                while pila and pila[-1] != nombre:
                    pila.pop()
                pila.pop()
            else:
                problemas.append(f'</{nombre}> no coincide con <{pila[-1]}>')
        else:
            pila.append(nombre)

    for nombre in reversed(pila):
        problemas.append(f'<{nombre}> sin cerrar')
    return problemas


totales = []
for ruta in sorted(glob.glob('*.html')):
    with open(ruta, encoding='utf-8') as fh:
        problemas = revisar(fh.read())
    if problemas:
        totales.append(f'{ruta}:')
        totales.extend(f'  - {p}' for p in problemas)
    else:
        print(f'OK   {ruta}')

if totales:
    print('\n'.join(totales))
    sys.exit(1)

print('\nEstructura HTML balanceada en todas las páginas')
