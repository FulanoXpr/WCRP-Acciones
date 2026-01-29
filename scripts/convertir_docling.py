#!/usr/bin/env python3
"""
Script para convertir PDFs de WCRP a Markdown usando Docling (IBM)
"""

import sys
from pathlib import Path
from datetime import datetime

# Configurar encoding para Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

from docling.document_converter import DocumentConverter

# Carpeta base del proyecto
BASE_DIR = Path(r"C:\Users\Foundation for PR\OneDrive - Foundation for Puerto Rico\Documents\WCRP Acciones")
OUTPUT_DIR = BASE_DIR / "MD V2"


def determinar_subrecipiente(pdf_path):
    """Determina el subrecipiente basandose en el nombre/ruta del PDF"""
    nombre = pdf_path.name.lower()
    ruta_str = str(pdf_path).lower()

    if "ibts" in ruta_str or "institute for building" in nombre:
        return "IBTS"
    elif "nmsc" in ruta_str or "national main street" in nombre or "mainstreet" in nombre or "nationalmainstreet" in nombre:
        return "NMSC"
    elif "peces" in ruta_str:
        return "PECES"
    elif "toa_baja" in ruta_str or "toa baja" in ruta_str or "lagos del plata" in nombre or "4ta secci" in nombre or "villas del sol" in nombre:
        return "Toa_Baja"
    else:
        return "OneStop"


def determinar_destino(pdf_path):
    """Determina la carpeta de destino"""
    # Determinar documento (4.2 o 5.1) basado en la carpeta padre
    if "\\5.1\\" in str(pdf_path) or "/5.1/" in str(pdf_path):
        documento = "5.1"
    elif "\\4.2\\" in str(pdf_path) or "/4.2/" in str(pdf_path):
        documento = "4.2"
    else:
        documento = "4.2"

    subrecipiente = determinar_subrecipiente(pdf_path)
    return OUTPUT_DIR / documento / subrecipiente


def encontrar_todos_pdfs():
    """Encuentra todos los PDFs en las carpetas 4.2/ y 5.1/"""
    pdfs = []
    for carpeta in ["4.2", "5.1"]:
        carpeta_path = BASE_DIR / carpeta
        if carpeta_path.exists():
            for pdf_path in carpeta_path.rglob("*.pdf"):
                pdfs.append(pdf_path)
    print(f"Total PDFs encontrados: {len(pdfs)}")
    return pdfs


def convertir_pdf(converter, pdf_path, output_dir):
    """Convierte un PDF a Markdown usando Docling"""
    try:
        print(f"  Procesando: {pdf_path.name}")

        # Crear carpeta de destino
        output_dir.mkdir(parents=True, exist_ok=True)

        # Convertir
        result = converter.convert(str(pdf_path))
        markdown = result.document.export_to_markdown()

        # Guardar
        md_path = output_dir / f"{pdf_path.stem}.md"
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write(markdown)

        print(f"  OK: {md_path.name}")
        return True

    except Exception as e:
        print(f"  ERROR: {str(e)[:100]}")
        return False


def main():
    print("=" * 60)
    print("CONVERSION DE PDFs WCRP A MARKDOWN CON DOCLING")
    print("=" * 60)

    # Encontrar PDFs
    pdfs = encontrar_todos_pdfs()
    if not pdfs:
        print("No se encontraron PDFs")
        return

    print(f"\nSalida: {OUTPUT_DIR}")
    print("\nInicializando Docling...")

    # Inicializar converter una sola vez
    converter = DocumentConverter()

    print("Iniciando conversion...\n")

    # Procesar PDFs
    resultados = {}
    for i, pdf_path in enumerate(pdfs, 1):
        print(f"[{i}/{len(pdfs)}]")
        destino = determinar_destino(pdf_path)
        exito = convertir_pdf(converter, pdf_path, destino)
        resultados[pdf_path.name] = exito

    # Resumen
    total_exitos = sum(1 for r in resultados.values() if r)
    print("\n" + "=" * 60)
    print("CONVERSION COMPLETADA")
    print("=" * 60)
    print(f"Exitosos: {total_exitos}/{len(resultados)}")
    print(f"Archivos en: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
