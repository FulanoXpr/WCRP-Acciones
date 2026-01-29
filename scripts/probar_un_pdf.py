#!/usr/bin/env python3
"""
Script de prueba: Convierte UN SOLO PDF para verificar la calidad
antes de procesar todos los documentos.

Uso:
    python probar_un_pdf.py "ruta/al/archivo.pdf"
"""

import sys
import subprocess
from pathlib import Path
import shutil


def probar_conversion(pdf_path: str):
    """Prueba la conversión de un PDF con MinerU"""

    pdf = Path(pdf_path)

    if not pdf.exists():
        print(f"❌ Archivo no encontrado: {pdf}")
        return

    if not pdf.suffix.lower() == '.pdf':
        print(f"❌ El archivo no es un PDF: {pdf}")
        return

    print("=" * 50)
    print("PRUEBA DE CONVERSIÓN CON MINERU")
    print("=" * 50)
    print(f"📄 Archivo: {pdf.name}")
    print(f"📁 Ubicación: {pdf.parent}")
    print()

    # Carpeta de salida
    output_dir = pdf.parent / "prueba_mineru"
    output_dir.mkdir(exist_ok=True)

    print("🔄 Procesando con MinerU...")
    print("   (Esto puede tomar 1-3 minutos)")
    print()

    try:
        # Ejecutar MinerU
        result = subprocess.run(
            ["magic-pdf", "-p", str(pdf), "-o", str(output_dir), "-m", "auto"],
            capture_output=True,
            text=True,
            shell=True,
            timeout=300
        )

        if result.returncode != 0:
            print(f"❌ Error: {result.stderr}")
            return

        # Buscar MD generado
        md_files = list(output_dir.rglob("*.md"))

        if not md_files:
            print("❌ No se generó archivo Markdown")
            return

        md_file = md_files[0]

        # Leer contenido
        with open(md_file, 'r', encoding='utf-8') as f:
            contenido = f.read()

        # Copiar a ubicación más accesible
        destino_final = pdf.parent / f"{pdf.stem}_MINERU.md"
        shutil.copy(md_file, destino_final)

        print("✅ CONVERSIÓN EXITOSA")
        print()
        print(f"📋 Archivo generado: {destino_final}")
        print(f"📊 Tamaño: {len(contenido):,} caracteres")
        print(f"📝 Líneas: {len(contenido.splitlines()):,}")
        print()
        print("=" * 50)
        print("VISTA PREVIA (primeras 50 líneas):")
        print("=" * 50)

        for i, linea in enumerate(contenido.splitlines()[:50], 1):
            print(f"{i:3}│ {linea[:80]}")

        print()
        print("=" * 50)
        print("VERIFICACIÓN DE CALIDAD:")
        print("=" * 50)

        # Verificar caracteres españoles
        tiene_acentos = any(c in contenido for c in 'áéíóúñÁÉÍÓÚÑ')
        tiene_corrupto = '�' in contenido or '?' in contenido.replace('¿', '').replace('?', '')
        tiene_tablas = '|' in contenido and '-|-' in contenido
        tiene_headers = contenido.count('#') > 3

        print(f"  ✓ Caracteres españoles: {'Sí' if tiene_acentos else 'No detectados'}")
        print(f"  {'✗' if tiene_corrupto else '✓'} Sin caracteres corruptos: {'No' if tiene_corrupto else 'Sí'}")
        print(f"  {'✓' if tiene_tablas else '○'} Tablas Markdown: {'Sí' if tiene_tablas else 'No'}")
        print(f"  {'✓' if tiene_headers else '○'} Encabezados (#): {'Sí' if tiene_headers else 'No'}")

        print()
        print(f"Abre el archivo para revisión completa:")
        print(f"  {destino_final}")

        # Limpiar temporal
        shutil.rmtree(output_dir, ignore_errors=True)

    except subprocess.TimeoutExpired:
        print("❌ Timeout: El procesamiento tomó más de 5 minutos")
    except Exception as e:
        print(f"❌ Error: {e}")


def main():
    if len(sys.argv) < 2:
        print("Uso: python probar_un_pdf.py <ruta_al_pdf>")
        print()
        print("Ejemplo:")
        print('  python probar_un_pdf.py "C:\\Documentos\\archivo.pdf"')

        # Sugerir un PDF existente
        base = Path(r"C:\Users\Foundation for PR\OneDrive - Foundation for Puerto Rico\Documents\WCRP Acciones")
        pdfs_existentes = list(base.rglob("*.pdf"))[:3]

        if pdfs_existentes:
            print()
            print("PDFs encontrados que puedes probar:")
            for pdf in pdfs_existentes:
                print(f'  python probar_un_pdf.py "{pdf}"')

        return

    probar_conversion(sys.argv[1])


if __name__ == "__main__":
    main()
