#!/usr/bin/env python3
"""
Script para convertir PDFs de WCRP a Markdown usando MinerU
Alternativa de alta calidad similar a LlamaParse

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

# Configuración de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('conversion_mineru.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


# ============================================================================
# CONFIGURACIÓN - Ajustar según tu estructura de carpetas
# ============================================================================

# Carpeta base del proyecto
BASE_DIR = Path(r"C:\Users\Foundation for PR\OneDrive - Foundation for Puerto Rico\Documents\WCRP Acciones")

# Carpeta donde están los PDFs originales (ajustar según ubicación real)
PDF_SOURCE_DIR = BASE_DIR / "PDFs"

# Carpeta de salida para los nuevos Markdown
OUTPUT_DIR = BASE_DIR / "MD_MinerU"

# Carpeta temporal para procesamiento
TEMP_DIR = BASE_DIR / "temp_mineru"

# Estructura de subrecipientes y documentos
ESTRUCTURA = {
    "4.2": ["IBTS", "NMSC", "OneStop", "PECES", "Toa_Baja"],
    "5.1": ["IBTS", "NMSC", "OneStop", "PECES", "Toa_Baja"]
}


# ============================================================================
# FUNCIONES PRINCIPALES
# ============================================================================

def verificar_instalacion():
    """Verifica que MinerU esté instalado correctamente"""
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
            logger.error("MinerU no está instalado correctamente")
            return False
    except FileNotFoundError:
        logger.error("MinerU (magic-pdf) no encontrado. Ejecuta: pip install magic-pdf[full]")
        return False


def crear_estructura_carpetas():
    """Crea la estructura de carpetas de salida"""
    for doc in ESTRUCTURA:
        for subrecipiente in ESTRUCTURA[doc]:
            carpeta = OUTPUT_DIR / doc / subrecipiente
            carpeta.mkdir(parents=True, exist_ok=True)
            logger.info(f"Carpeta creada/verificada: {carpeta}")

    TEMP_DIR.mkdir(parents=True, exist_ok=True)


def encontrar_pdfs(carpeta_origen: Path) -> list:
    """Encuentra todos los PDFs en la carpeta origen"""
    pdfs = []

    if not carpeta_origen.exists():
        logger.warning(f"Carpeta no existe: {carpeta_origen}")
        return pdfs

    for pdf_path in carpeta_origen.rglob("*.pdf"):
        pdfs.append(pdf_path)
        logger.debug(f"PDF encontrado: {pdf_path.name}")

    logger.info(f"Total PDFs encontrados: {len(pdfs)}")
    return pdfs


def determinar_destino(pdf_path: Path) -> Path:
    """Determina la carpeta de destino basándose en el nombre/ruta del PDF"""
    nombre = pdf_path.name.lower()
    ruta_str = str(pdf_path).lower()

    # Determinar documento (4.2 o 5.1)
    if "5.1" in nombre or "5.1" in ruta_str or "ka 5.1" in nombre or "logro 5" in nombre:
        documento = "5.1"
    elif "4.2" in nombre or "4.2" in ruta_str or "ka 4.2" in nombre or "fase 3" in nombre:
        documento = "4.2"
    else:
        # Default basado en contenido del nombre
        if "implementation" in nombre or "implementación" in nombre or "implementacion" in nombre:
            documento = "5.1"
        else:
            documento = "4.2"

    # Determinar subrecipiente
    subrecipiente = "OneStop"  # Default

    if "ibts" in ruta_str or "institute for building" in nombre:
        subrecipiente = "IBTS"
    elif "nmsc" in ruta_str or "national main street" in nombre or "mainstreet" in nombre:
        subrecipiente = "NMSC"
    elif "peces" in ruta_str:
        subrecipiente = "PECES"
    elif "toa_baja" in ruta_str or "toa baja" in ruta_str or "lagos del plata" in nombre or "4ta secci" in nombre:
        subrecipiente = "Toa_Baja"
    elif "onestop" in ruta_str or "one stop" in ruta_str:
        subrecipiente = "OneStop"

    return OUTPUT_DIR / documento / subrecipiente


def convertir_pdf_mineru(pdf_path: Path, output_dir: Path) -> bool:
    """Convierte un PDF a Markdown usando MinerU"""
    try:
        logger.info(f"Procesando: {pdf_path.name}")

        # Crear carpeta temporal única para este PDF
        temp_output = TEMP_DIR / pdf_path.stem
        temp_output.mkdir(parents=True, exist_ok=True)

        # Ejecutar MinerU
        cmd = [
            "magic-pdf",
            "-p", str(pdf_path),
            "-o", str(temp_output),
            "-m", "auto"  # Modo automático (detecta si necesita OCR)
        ]

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            shell=True,
            timeout=300  # 5 minutos máximo por PDF
        )

        if result.returncode != 0:
            logger.error(f"Error procesando {pdf_path.name}: {result.stderr}")
            return False

        # Buscar el archivo MD generado
        md_files = list(temp_output.rglob("*.md"))

        if not md_files:
            logger.warning(f"No se generó MD para: {pdf_path.name}")
            return False

        # Copiar el MD a la carpeta de destino
        md_source = md_files[0]
        md_dest = output_dir / f"{pdf_path.stem}.md"

        # Leer y limpiar el contenido
        with open(md_source, 'r', encoding='utf-8') as f:
            contenido = f.read()

        # Post-procesamiento para mejorar la calidad
        contenido = post_procesar_markdown(contenido)

        # Guardar archivo final
        with open(md_dest, 'w', encoding='utf-8') as f:
            f.write(contenido)

        logger.info(f"✓ Convertido: {md_dest.name}")

        # Limpiar carpeta temporal
        shutil.rmtree(temp_output, ignore_errors=True)

        return True

    except subprocess.TimeoutExpired:
        logger.error(f"Timeout procesando: {pdf_path.name}")
        return False
    except Exception as e:
        logger.error(f"Error inesperado con {pdf_path.name}: {str(e)}")
        return False


def post_procesar_markdown(contenido: str) -> str:
    """Limpia y mejora el Markdown generado"""

    # Reemplazos para mejorar estructura
    reemplazos = [
        # Convertir encabezados comunes a formato Markdown
        ("META 1:", "# META 1:"),
        ("META 2:", "# META 2:"),
        ("META 3:", "# META 3:"),
        ("META 4:", "# META 4:"),
        ("META 5:", "# META 5:"),
        ("META 6:", "# META 6:"),
        ("OBJETIVO ", "## OBJETIVO "),
        ("ACCIÓN ", "### ACCIÓN "),
        ("Objetivo ", "## Objetivo "),
        ("Acción ", "### Acción "),
        ("VISIÓN:", "## VISIÓN:"),
        ("Visión:", "## Visión:"),

        # Limpiar bullets incorrectos
        ("• ", "- "),
        ("● ", "- "),
        ("○ ", "  - "),

        # Limpiar saltos de línea excesivos
        ("\n\n\n\n", "\n\n"),
        ("\n\n\n", "\n\n"),
    ]

    for viejo, nuevo in reemplazos:
        contenido = contenido.replace(viejo, nuevo)

    # Evitar duplicar # si ya existe
    lineas = contenido.split('\n')
    lineas_limpias = []

    for linea in lineas:
        # Evitar doble ##
        while linea.startswith('## #') or linea.startswith('# #'):
            linea = linea.replace('## #', '## ').replace('# #', '# ')
        lineas_limpias.append(linea)

    return '\n'.join(lineas_limpias)


def generar_resumen(resultados: dict):
    """Genera un resumen de la conversión"""
    resumen_path = OUTPUT_DIR / "RESUMEN_CONVERSION_MINERU.md"

    total_exitos = sum(1 for r in resultados.values() if r)
    total_fallos = sum(1 for r in resultados.values() if not r)

    contenido = f"""# Resumen de Conversión con MinerU

## Fecha de Procesamiento
{datetime.now().strftime("%d de %B de %Y, %H:%M")}

## Estadísticas
- **Total procesados:** {len(resultados)}
- **Exitosos:** {total_exitos}
- **Fallidos:** {total_fallos}
- **Tasa de éxito:** {(total_exitos/len(resultados)*100):.1f}%

## Herramienta Utilizada
- **MinerU (magic-pdf)**
- Modo: Automático (auto)

---

## Archivos Procesados

### Exitosos
"""

    for pdf, exito in resultados.items():
        if exito:
            contenido += f"- ✓ {pdf}\n"

    contenido += "\n### Fallidos\n"

    for pdf, exito in resultados.items():
        if not exito:
            contenido += f"- ✗ {pdf}\n"

    contenido += f"""
---

## Estructura de Salida

```
{OUTPUT_DIR.name}/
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

---

## Notas
- Los archivos fueron post-procesados para mejorar el formato Markdown
- Se aplicó limpieza de encabezados y listas
- Codificación: UTF-8
"""

    with open(resumen_path, 'w', encoding='utf-8') as f:
        f.write(contenido)

    logger.info(f"Resumen guardado en: {resumen_path}")


def main():
    """Función principal"""
    print("=" * 60)
    print("CONVERSIÓN DE PDFs WCRP A MARKDOWN CON MINERU")
    print("=" * 60)

    # Verificar instalación
    if not verificar_instalacion():
        print("\n⚠️  INSTRUCCIONES DE INSTALACIÓN:")
        print("1. pip install magic-pdf[full]")
        print("2. Reiniciar terminal")
        print("3. Ejecutar este script nuevamente")
        sys.exit(1)

    # Crear estructura
    crear_estructura_carpetas()

    # Verificar carpeta de PDFs
    if not PDF_SOURCE_DIR.exists():
        print(f"\n⚠️  No se encontró la carpeta de PDFs: {PDF_SOURCE_DIR}")
        print("\nOpciones:")
        print(f"1. Crear la carpeta y colocar los PDFs ahí")
        print(f"2. Modificar PDF_SOURCE_DIR en este script")

        # Intentar buscar PDFs en ubicaciones alternativas
        alternativas = [
            BASE_DIR / "PDF",
            BASE_DIR / "Originales",
            BASE_DIR / "Source",
            BASE_DIR.parent / "PDFs"
        ]

        for alt in alternativas:
            if alt.exists():
                pdfs_encontrados = list(alt.rglob("*.pdf"))
                if pdfs_encontrados:
                    print(f"\n✓ PDFs encontrados en: {alt}")
                    print(f"  Total: {len(pdfs_encontrados)} archivos")

        sys.exit(1)

    # Encontrar PDFs
    pdfs = encontrar_pdfs(PDF_SOURCE_DIR)

    if not pdfs:
        print(f"\n⚠️  No se encontraron PDFs en: {PDF_SOURCE_DIR}")
        sys.exit(1)

    print(f"\n📄 PDFs encontrados: {len(pdfs)}")
    print(f"📁 Salida: {OUTPUT_DIR}")

    # Confirmar
    respuesta = input("\n¿Continuar con la conversión? (s/n): ")
    if respuesta.lower() != 's':
        print("Cancelado.")
        sys.exit(0)

    # Procesar PDFs
    resultados = {}

    for i, pdf_path in enumerate(pdfs, 1):
        print(f"\n[{i}/{len(pdfs)}] {pdf_path.name}")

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
    print("CONVERSIÓN COMPLETADA")
    print("=" * 60)
    total_exitos = sum(1 for r in resultados.values() if r)
    print(f"✓ Exitosos: {total_exitos}/{len(resultados)}")
    print(f"📁 Archivos en: {OUTPUT_DIR}")
    print(f"📋 Resumen en: {OUTPUT_DIR / 'RESUMEN_CONVERSION_MINERU.md'}")


if __name__ == "__main__":
    main()
