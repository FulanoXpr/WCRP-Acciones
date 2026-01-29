# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a document repository for the **WCRP (Whole Community Resilience Planning)** program by Foundation for Puerto Rico. It contains planning reports and implementation strategies for community resilience actions across Puerto Rico communities.

**Content types:**
- PDF reports organized by Key Activity (4.2 Community Resilience Actions, 5.1 Implementation Strategies)
- Markdown conversions of these PDFs in the `MD/` folder
- Conversion scripts in `scripts/`
- Excel inventory file (`Inventario_Acciones_Resiliencia_WCRP.xlsx`)

## Document Structure

```
WCRP Acciones/
├── 4.2/                    # Key Activity 4.2 - Community Resilience Actions PDFs
├── 5.1/                    # Key Activity 5.1 - Implementation Strategies PDFs
├── MD/                     # Markdown conversions organized by KA/subrecipient
│   ├── 4.2/
│   │   ├── IBTS/
│   │   ├── NMSC/
│   │   ├── OneStop/
│   │   ├── PECES/
│   │   └── Toa_Baja/
│   └── 5.1/
│       └── ... (same structure)
└── scripts/                # PDF conversion utilities
```

**Subrecipients (implementing organizations):**
- **OneStop** - One Stop Career of PR, Inc.
- **IBTS** - Institute for Building Technology and Safety
- **PECES** - Para la Naturaleza affiliate
- **NMSC** - National Main Street Center
- **Toa Baja** - Municipality-specific documents

## PDF Conversion

**Preferred tool: Docling (IBM)** - Works well for Spanish documents with complex tables.

The original markdown files in `MD/` were converted using `markitdown` but have quality issues (character encoding problems with Spanish, broken formatting). Re-converted files using Docling are in `MD V2/`.

### Estado de Conversión (Enero 2026)

| Carpeta | PDFs Totales | Convertidos (MD V2) | Pendientes |
|---------|--------------|---------------------|------------|
| 4.2/    | 35           | 29                  | 6          |
| 5.1/    | 38           | 0                   | 38         |
| **Total** | **73**     | **29**              | **44**     |

**Próximos pasos:**
1. Completar conversión de 4.2/ (faltan ~6 archivos)
2. Convertir todos los PDFs de 5.1/ (38 archivos)

### Running the conversion with Docling

```bash
cd scripts

# Install Docling (si no está instalado)
pip install docling

# Convert all PDFs
python convertir_docling.py
```

**Nota:** El script procesa TODOS los PDFs cada vez. Los archivos ya convertidos se sobrescriben. El proceso puede tomar varios minutos por archivo.

The script `convertir_docling.py` processes PDFs from `4.2/` and `5.1/` folders and outputs to `MD V2/` organized by subrecipient.

### Alternative: MinerU

MinerU (`magic-pdf`) is also available but requires downloading large models (~2GB). Use `convertir_pdfs_mineru.py` if Docling doesn't meet needs.

## Known Issues

Current markdown files in `MD/` have:
- Character corruption (á→`�`, ñ→`�`, fi ligatures→`?`)
- Missing Markdown heading syntax
- Fragmented text from PDF column extraction
- Inconsistent list formatting

See `RECOMENDACIONES_CALIDAD_MD.md` for detailed quality analysis.

## Language

All documents are in **Spanish**. Community names, resilience actions, and planning terminology are in Spanish.
