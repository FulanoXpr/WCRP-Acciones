#!/usr/bin/env python3
"""
Script para convertir todos los PDFs de WCRP a Markdown usando MinerU
Procesa PDFs directamente desde las carpetas 4.2/ y 5.1/

Autor: Foundation for Puerto Rico
Fecha: Enero 2026
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path
from datetime import datetime
import logging

# Configurar encoding para Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

# Configuracion de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('conversion_mineru_all.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Carpeta base del proyecto
BASE_DIR = Path(r"C:\Users\Foundation for PR\OneDrive - Foundation for Puerto Rico\Documents\WCRP Acciones")

# Carpeta de salida para los nuevos Markdown
OUTPUT_DIR = BASE_DIR / "MD V2"

# Carpeta temporal para procesamiento
TEMP_DIR = BASE_DIR / "temp_mineru"


def verificar_instalacion():
    """Verifica que MinerU este instalado correctamente"""
    try:
        result = subprocess.run(
            ["magic-pdf", "--version"],
            capture_output=True,
            text=True,
            shell=True
        )
        if result.returncode == 0:
            logger.info(f"MinerU instalado: {result.stdout.strip()}")
            return True
        else:
            logger.error("MinerU no esta instalado correctamente")
            return False
    except FileNotFoundError:
        logger.error("MinerU (magic-pdf) no encontrado")
        return False


def encontrar_todos_pdfs():
    """Encuentra todos los PDFs en las carpetas 4.2/ y 5.1/"""
    pdfs = []

    for carpeta in ["4.2", "5.1"]:
        carpeta_path = BASE_DIR / carpeta
        if carpeta_path.exists():
            for pdf_path in carpeta_path.rglob("*.pdf"):
                pdfs.append(pdf_path)
                logger.debug(f"PDF encontrado: {pdf_path.name}")

    logger.info(f"Total PDFs encontrados: {len(pdfs)}")
    return pdfs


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
    """Determina la carpeta de destino basandose en el nombre/ruta del PDF"""
    nombre = pdf_path.name.lower()
    ruta_str = str(pdf_path).lower()

    # Determinar documento (4.2 o 5.1) basado en la carpeta padre
    if "\\5.1\\" in str(pdf_path) or "/5.1/" in str(pdf_path):
        documento = "5.1"
    elif "\\4.2\\" in str(pdf_path) or "/4.2/" in str(pdf_path):
        documento = "4.2"
    else:
        documento = "4.2"  # Default

    subrecipiente = determinar_subrecipiente(pdf_path)

    return OUTPUT_DIR / documento / subrecipiente


def convertir_pdf_mineru(pdf_path, output_dir):
    """Convierte un PDF a Markdown usando MinerU"""
    try:
        logger.info(f"Procesando: {pdf_path.name}")

        # Crear carpeta de destino
        output_dir.mkdir(parents=True, exist_ok=True)

        # Crear carpeta temporal unica para este PDF
        temp_output = TEMP_DIR / pdf_path.stem
        temp_output.mkdir(parents=True, exist_ok=True)

        # Ejecutar MinerU
        cmd = f'magic-pdf -p "{pdf_path}" -o "{temp_output}" -m auto'

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            shell=True,
            timeout=600,  # 10 minutos maximo por PDF
            encoding='utf-8',
            errors='replace'
        )

        if result.returncode != 0:
            logger.error(f"Error procesando {pdf_path.name}: {result.stderr[:500]}")
            return False

        # Buscar el archivo MD generado
        md_files = list(temp_output.rglob("*.md"))

        if not md_files:
            logger.warning(f"No se genero MD para: {pdf_path.name}")
            return False

        # Copiar el MD a la carpeta de destino
        md_source = md_files[0]
        md_dest = output_dir / f"{pdf_path.stem}.md"

        # Leer y limpiar el contenido
        with open(md_source, 'r', encoding='utf-8', errors='replace') as f:
            contenido = f.read()

        # Post-procesamiento para mejorar la calidad
        contenido = post_procesar_markdown(contenido)

        # Guardar archivo final
        with open(md_dest, 'w', encoding='utf-8') as f:
            f.write(contenido)

        logger.info(f"OK: {md_dest.name}")

        # Limpiar carpeta temporal
        shutil.rmtree(temp_output, ignore_errors=True)

        return True

    except subprocess.TimeoutExpired:
        logger.error(f"Timeout procesando: {pdf_path.name}")
        return False
    except Exception as e:
        logger.error(f"Error inesperado con {pdf_path.name}: {str(e)}")
        return False


def post_procesar_markdown(contenido):
    """Limpia y mejora el Markdown generado"""

    reemplazos = [
        # Limpiar bullets incorrectos
        ("• ", "- "),
        ("● ", "- "),
        ("○ ", "  - "),

        # Limpiar saltos de linea excesivos
        ("\n\n\n\n", "\n\n"),
        ("\n\n\n", "\n\n"),
    ]

    for viejo, nuevo in reemplazos:
        contenido = contenido.replace(viejo, nuevo)

    return contenido


def generar_resumen(resultados):
    """Genera un resumen de la conversion"""
    resumen_path = OUTPUT_DIR / "RESUMEN_CONVERSION_MINERU.md"

    total_exitos = sum(1 for r in resultados.values() if r)
    total_fallos = sum(1 for r in resultados.values() if not r)

    contenido = f"""# Resumen de Conversion con MinerU

## Fecha de Procesamiento
{datetime.now().strftime("%d de enero de %Y, %H:%M")}

## Estadisticas
- **Total procesados:** {len(resultados)}
- **Exitosos:** {total_exitos}
- **Fallidos:** {total_fallos}
- **Tasa de exito:** {(total_exitos/len(resultados)*100) if resultados else 0:.1f}%

## Herramienta Utilizada
- **MinerU (magic-pdf)**
- Modo: Automatico (auto)

---

## Archivos Procesados

### Exitosos
"""

    for pdf, exito in resultados.items():
        if exito:
            contenido += f"- {pdf}\n"

    contenido += "\n### Fallidos\n"

    for pdf, exito in resultados.items():
        if not exito:
            contenido += f"- {pdf}\n"

    contenido += """
---

## Estructura de Salida

```
MD V2/
├── 4.2/
│   ├── IBTS/
│   ├── NMSC/
│   ├── OneStop/
│   ├── PECES/
│   └── Toa_Baja/
└── 5.1/
    ├── IBTS/
    ├── NMSC/
    ├── OneStop/
    ├── PECES/
    └── Toa_Baja/
```
"""

    with open(resumen_path, 'w', encoding='utf-8') as f:
        f.write(contenido)

    logger.info(f"Resumen guardado en: {resumen_path}")


def main():
    print("=" * 60)
    print("CONVERSION DE PDFs WCRP A MARKDOWN CON MINERU")
    print("=" * 60)

    # Verificar instalacion
    if not verificar_instalacion():
        print("\nMinerU no esta instalado. Ejecuta: pip install magic-pdf[full]")
        sys.exit(1)

    # Crear carpetas de salida
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    TEMP_DIR.mkdir(parents=True, exist_ok=True)

    # Encontrar PDFs
    pdfs = encontrar_todos_pdfs()

    if not pdfs:
        print("\nNo se encontraron PDFs")
        sys.exit(1)

    print(f"\nPDFs encontrados: {len(pdfs)}")
    print(f"Salida: {OUTPUT_DIR}")
    print("\nIniciando conversion...\n")

    # Procesar PDFs
    resultados = {}

    for i, pdf_path in enumerate(pdfs, 1):
        print(f"[{i}/{len(pdfs)}] {pdf_path.name}")

        # Determinar destino
        destino = determinar_destino(pdf_path)

        # Convertir
        exito = convertir_pdf_mineru(pdf_path, destino)
        resultados[pdf_path.name] = exito

    # Generar resumen
    generar_resumen(resultados)

    # Limpiar carpeta temporal
    if TEMP_DIR.exists():
        shutil.rmtree(TEMP_DIR, ignore_errors=True)

    # Resumen final
    print("\n" + "=" * 60)
    print("CONVERSION COMPLETADA")
    print("=" * 60)
    total_exitos = sum(1 for r in resultados.values() if r)
    print(f"Exitosos: {total_exitos}/{len(resultados)}")
    print(f"Archivos en: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
