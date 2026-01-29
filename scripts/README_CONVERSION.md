# Guía de Conversión de PDFs con MinerU

## Descripción

Este script convierte los documentos PDF del programa WCRP a formato Markdown de alta calidad usando **MinerU**, una herramienta open-source comparable a LlamaParse.

---

## Requisitos

- **Python 3.9+**
- **8GB+ RAM** (recomendado para documentos grandes)
- **GPU NVIDIA** (opcional, mejora velocidad y calidad)

---

## Instalación

### Opción 1: Automática (Windows)
```batch
instalar_mineru.bat
```

### Opción 2: Manual
```bash
# Instalar MinerU
pip install magic-pdf[full]

# Verificar instalación
magic-pdf --version
```

### Con GPU (CUDA) - Opcional pero Recomendado
```bash
pip install magic-pdf[full-cuda]
```

---

## Uso

### 1. Preparar los PDFs

Coloca los PDFs originales en esta estructura:

```
WCRP Acciones/
├── PDFs/
│   ├── 4.2/
│   │   ├── IBTS/
│   │   ├── NMSC/
│   │   ├── OneStop/
│   │   ├── PECES/
│   │   └── Toa_Baja/
│   └── 5.1/
│       ├── IBTS/
│       ├── NMSC/
│       ├── OneStop/
│       ├── PECES/
│       └── Toa_Baja/
└── scripts/
    └── convertir_pdfs_mineru.py
```

O simplemente coloca todos los PDFs en `PDFs/` - el script detectará automáticamente a qué carpeta pertenecen.

### 2. Ejecutar conversión

```bash
cd scripts
python convertir_pdfs_mineru.py
```

### 3. Resultados

Los archivos Markdown se guardarán en:
```
WCRP Acciones/
└── MD_MinerU/
    ├── 4.2/
    │   ├── IBTS/
    │   ├── NMSC/
    │   └── ...
    └── 5.1/
        └── ...
```

---

## Configuración Avanzada

Edita `convertir_pdfs_mineru.py` para ajustar:

```python
# Carpeta de PDFs originales
PDF_SOURCE_DIR = BASE_DIR / "PDFs"

# Carpeta de salida
OUTPUT_DIR = BASE_DIR / "MD_MinerU"
```

---

## Comparación de Calidad

| Herramienta | Tablas | Español | Estructura | Costo |
|-------------|--------|---------|------------|-------|
| LlamaParse | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | $$ |
| **MinerU** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Gratis |
| Marker | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | Gratis |
| markitdown | ⭐⭐ | ⭐⭐ | ⭐⭐ | Gratis |

---

## Solución de Problemas

### Error: "magic-pdf not found"
```bash
# Reinstalar
pip uninstall magic-pdf
pip install magic-pdf[full]
# Cerrar y abrir nueva terminal
```

### Error de memoria
- Procesa los PDFs en lotes más pequeños
- Cierra otras aplicaciones
- Considera usar versión con GPU

### Caracteres extraños en español
Los archivos ya deberían estar en UTF-8. Si persisten problemas:
```python
# Agregar al inicio del script
import sys
sys.stdout.reconfigure(encoding='utf-8')
```

### PDF específico falla
Algunos PDFs escaneados requieren OCR adicional:
```bash
magic-pdf -p documento.pdf -o ./output -m ocr
```

---

## Soporte

- **MinerU Docs:** https://github.com/opendatalab/MinerU
- **Issues:** Revisar logs en `conversion_mineru.log`

---

## Créditos

- **MinerU** - OpenDataLab / Shanghai AI Lab
- **Script** - Foundation for Puerto Rico, 2026
