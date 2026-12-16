"""
Genera el informe final en Word (.docx) a partir de los documentos Markdown.

Uso:
    python documentacion/generar_informe_docx.py

Requiere python-docx:
    pip install python-docx
"""
from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.shared import Pt, RGBColor, Cm

BASE = Path(__file__).resolve().parent
SALIDA = BASE / 'Informe_Final_DSM.docx'

DOCUMENTOS = [
    ('Resumen ejecutivo', '00_RESUMEN_EJECUTIVO.md'),
    ('Documentación final', '01_DOCUMENTACION_FINAL.md'),
    ('Estándares de calidad', '02_ESTANDARES_CALIDAD.md'),
    ('Plan de mantención', '03_PLAN_MANTENCION.md'),
    ('Resultados y evidencia', '05_RESULTADOS.md'),
    ('Anexo: guion de demo', '04_GUION_DEMO.md'),
    ('Anexo: defensa', '08_DEFENSA_PREGUNTAS.md'),
]

AZUL = RGBColor(0x0B, 0x25, 0x45)
AZUL_CLARO = RGBColor(0x1B, 0x4F, 0x72)
GRIS = RGBColor(0x56, 0x65, 0x73)


def configurar_estilos(doc: Document) -> None:
    normal = doc.styles['Normal']
    normal.font.name = 'Calibri'
    normal.font.size = Pt(10.5)
    normal.paragraph_format.space_after = Pt(6)

    for nivel, tamano in ((1, 18), (2, 14), (3, 12)):
        estilo = doc.styles[f'Heading {nivel}']
        estilo.font.name = 'Calibri'
        estilo.font.size = Pt(tamano)
        estilo.font.color.rgb = AZUL if nivel == 1 else AZUL_CLARO
        estilo.font.bold = True
        estilo.paragraph_format.space_before = Pt(14 if nivel == 1 else 10)
        estilo.paragraph_format.space_after = Pt(6)


def portada(doc: Document) -> None:
    for _ in range(6):
        doc.add_paragraph()

    titulo = doc.add_paragraph()
    titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = titulo.add_run('Portal de Salud Municipal')
    run.font.size = Pt(30)
    run.font.bold = True
    run.font.color.rgb = AZUL

    subtitulo = doc.add_paragraph()
    subtitulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitulo.add_run('Departamento de Salud Municipal\nPadre Las Casas')
    run.font.size = Pt(16)
    run.font.color.rgb = AZUL_CLARO

    doc.add_paragraph()
    linea = doc.add_paragraph()
    linea.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = linea.add_run('Informe final del proyecto')
    run.font.size = Pt(13)
    run.font.color.rgb = GRIS

    for _ in range(8):
        doc.add_paragraph()

    datos = doc.add_paragraph()
    datos.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = datos.add_run(
        'Aplicación web Django 5.2 + SQLite\n'
        'Documentación, estándares, resultados y plan de mantención\n'
        'Versión 1.0 – 2026'
    )
    run.font.size = Pt(11)
    run.font.color.rgb = GRIS

    doc.add_page_break()


def agregar_texto_con_negritas(parrafo, texto: str) -> None:
    """Convierte **negritas** y `código` en runs con formato."""
    partes = re.split(r'(\*\*.+?\*\*|`.+?`)', texto)
    for parte in partes:
        if not parte:
            continue
        if parte.startswith('**') and parte.endswith('**'):
            run = parrafo.add_run(parte[2:-2])
            run.bold = True
        elif parte.startswith('`') and parte.endswith('`'):
            run = parrafo.add_run(parte[1:-1])
            run.font.name = 'Consolas'
            run.font.size = Pt(9.5)
            run.font.color.rgb = AZUL_CLARO
        else:
            parrafo.add_run(parte)


def es_tabla(linea: str) -> bool:
    return linea.strip().startswith('|') and linea.strip().endswith('|')


def agregar_tabla(doc: Document, filas: list[str]) -> None:
    celdas = [
        [c.strip() for c in fila.strip().strip('|').split('|')]
        for fila in filas
        if not re.match(r'^\|[\s:\-|]+\|$', fila.strip())
    ]
    if not celdas:
        return
    ancho = max(len(f) for f in celdas)
    tabla = doc.add_table(rows=len(celdas), cols=ancho)
    tabla.style = 'Light Grid Accent 1'
    tabla.autofit = True

    for i, fila in enumerate(celdas):
        for j in range(ancho):
            texto = fila[j] if j < len(fila) else ''
            celda = tabla.cell(i, j)
            celda.text = ''
            parrafo = celda.paragraphs[0]
            agregar_texto_con_negritas(parrafo, texto)
            for run in parrafo.runs:
                run.font.size = Pt(9)
                if i == 0:
                    run.bold = True

    doc.add_paragraph()


def convertir_markdown(doc: Document, ruta: Path) -> None:
    lineas = ruta.read_text(encoding='utf-8').splitlines()
    i = 0
    en_codigo = False
    buffer_tabla: list[str] = []

    while i < len(lineas):
        linea = lineas[i]
        limpia = linea.strip()

        if en_codigo:
            if limpia.startswith('```'):
                en_codigo = False
                doc.add_paragraph()
            else:
                parrafo = doc.add_paragraph()
                run = parrafo.add_run(linea)
                run.font.name = 'Consolas'
                run.font.size = Pt(9)
                parrafo.paragraph_format.space_after = Pt(0)
                parrafo.paragraph_format.left_indent = Cm(0.5)
            i += 1
            continue

        if limpia.startswith('```'):
            en_codigo = True
            i += 1
            continue

        if es_tabla(linea):
            buffer_tabla.append(linea)
            if i + 1 < len(lineas) and not es_tabla(lineas[i + 1]):
                agregar_tabla(doc, buffer_tabla)
                buffer_tabla = []
            i += 1
            continue

        if not limpia:
            i += 1
            continue

        if limpia in ('---', '***'):
            i += 1
            continue

        if limpia.startswith('#'):
            nivel = len(limpia) - len(limpia.lstrip('#'))
            texto = limpia[nivel:].strip()
            doc.add_heading(texto, level=min(nivel, 3))
            i += 1
            continue

        if limpia.startswith('> '):
            parrafo = doc.add_paragraph()
            parrafo.paragraph_format.left_indent = Cm(0.8)
            run = parrafo.add_run(limpia[2:])
            run.italic = True
            run.font.color.rgb = GRIS
            i += 1
            continue

        if re.match(r'^[-*] ', limpia):
            parrafo = doc.add_paragraph(style='List Bullet')
            agregar_texto_con_negritas(parrafo, limpia[2:])
            i += 1
            continue

        if re.match(r'^\d+\. ', limpia):
            parrafo = doc.add_paragraph(style='List Number')
            agregar_texto_con_negritas(parrafo, re.sub(r'^\d+\.\s*', '', limpia))
            i += 1
            continue

        parrafo = doc.add_paragraph()
        agregar_texto_con_negritas(parrafo, limpia)
        i += 1


def main() -> None:
    doc = Document()
    seccion = doc.sections[0]
    seccion.top_margin = Cm(2.2)
    seccion.bottom_margin = Cm(2.2)
    seccion.left_margin = Cm(2.4)
    seccion.right_margin = Cm(2.4)

    configurar_estilos(doc)
    portada(doc)

    for indice, (titulo, archivo) in enumerate(DOCUMENTOS):
        ruta = BASE / archivo
        if not ruta.exists():
            print(f'  aviso: no se encontró {archivo}')
            continue
        if indice > 0:
            doc.add_page_break()
        convertir_markdown(doc, ruta)

    doc.save(SALIDA)
    print(f'Informe generado: {SALIDA}')


if __name__ == '__main__':
    main()
