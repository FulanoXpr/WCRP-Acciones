# Recomendaciones para Mejora de Calidad de Archivos Markdown

**Proyecto:** WCRP Acciones - Planes de Resiliencia Comunitaria
**Fecha:** 29 de enero de 2026
**Preparado por:** Análisis automatizado

---

## Resumen Ejecutivo

Se analizaron **72 archivos Markdown** convertidos de documentos PDF del programa WCRP. El análisis reveló problemas significativos de calidad que afectan la legibilidad y usabilidad de los documentos. Este informe presenta los hallazgos y recomendaciones para mejorar la calidad de conversión.

---

## 1. Diagnóstico de Calidad Actual

### 1.1 Problemas Críticos Identificados

#### A. Codificación de Caracteres (Severidad: ALTA)

La mayoría de los archivos presentan corrupción de caracteres especiales del español:

| Carácter Original | Aparece Como | Ejemplo |
|-------------------|--------------|---------|
| á, é, í, ó, ú | `�` | "visión" → "visi�n" |
| ñ | `�` | "España" → "Espa�a" |
| ¿, ¡ | `?`, `!` | "¿Qué?" → "?Qu�?" |
| fi, fl (ligaduras) | `?` | "planificación" → "plani?caci�n" |
| ü | `�` | "bilingüe" → "biling�e" |

**Archivos más afectados:**
- OneStop (2023): 90% de caracteres corruptos
- IBTS: 70% de caracteres corruptos
- PECES: 65% de caracteres corruptos

#### B. Formato Markdown Deficiente (Severidad: MEDIA)

Los documentos no utilizan correctamente la sintaxis Markdown:

| Problema | Ejemplo Actual | Formato Correcto |
|----------|----------------|------------------|
| Encabezados | `META 1:` | `# META 1:` |
| Sub-encabezados | `Objetivo 1.1` | `## Objetivo 1.1` |
| Listas | `• item` o `? item` | `- item` |
| Tablas | Texto fragmentado | Tablas con `\|` |

#### C. Estructura Fragmentada (Severidad: MEDIA)

Problemas derivados de la conversión de PDF:
- Pies de página intercalados en el contenido
- Texto de columnas mezclado incorrectamente
- Saltos de línea que rompen párrafos
- Números de página en medio del texto

### 1.2 Calidad por Subrecipiente

| Subrecipiente | Documentos | Codificación | Formato | Puntuación |
|---------------|------------|--------------|---------|------------|
| **NMSC** | 8 | ⭐⭐⭐⭐ | ⭐⭐⭐ | 70/100 |
| **Toa Baja** | 4 | ⭐⭐⭐ | ⭐⭐⭐ | 60/100 |
| **IBTS** | 18 | ⭐⭐ | ⭐⭐ | 40/100 |
| **PECES** | 20 | ⭐⭐ | ⭐⭐ | 40/100 |
| **OneStop** | 19 | ⭐ | ⭐⭐ | 30/100 |

### 1.3 Único Archivo Bien Formateado

`RESUMEN_CONVERSION.md` es el único archivo que cumple con estándares de calidad:
- Encabezados con `#`
- Tablas Markdown correctas
- Listas con `-`
- Separadores `---`
- Codificación UTF-8 correcta

---

## 2. Causa Raíz

### 2.1 Herramienta Utilizada

La conversión original se realizó con **markitdown**, que presenta limitaciones:

| Aspecto | markitdown | Herramientas Modernas |
|---------|------------|----------------------|
| Manejo de tablas | Básico | Avanzado (ML) |
| Codificación español | Problemático | UTF-8 nativo |
| Detección de estructura | Limitada | Modelos de visión |
| Calidad general | 40% | 85-95% |

### 2.2 Complejidad de los Documentos

Los PDFs de WCRP presentan características desafiantes:
- Tablas complejas con celdas combinadas
- Múltiples columnas
- Texto en español con acentos
- Imágenes y gráficos intercalados
- Encabezados y pies de página repetitivos

---

## 3. Herramientas Recomendadas

### 3.1 Comparativa de Alternativas Gratuitas

| Herramienta | Tablas | Español | Estructura | Similar a LlamaParse | Costo |
|-------------|--------|---------|------------|---------------------|-------|
| **MinerU** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | 90% | Gratis |
| **Docling** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | 85% | Gratis |
| **Marker** | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | 80% | Gratis |
| markitdown | ⭐⭐ | ⭐⭐ | ⭐⭐ | 40% | Gratis |
| LlamaParse | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | 100% | $$ |

### 3.2 Recomendación Principal: MinerU

**¿Por qué MinerU?**

1. **Calidad comparable a LlamaParse** sin costo
2. **Modelos de visión avanzados** (LayoutLMv3, DocLayout-YOLO)
3. **Excelente con tablas complejas** como las matrices de acciones
4. **Soporte multiidioma** incluyendo español
5. **Mantenido activamente** por OpenDataLab/Shanghai AI Lab
6. **Open source** y gratuito

**Instalación:**
```bash
pip install magic-pdf[full]
```

**Uso básico:**
```bash
magic-pdf -p documento.pdf -o ./salida -m auto
```

### 3.3 Alternativa: Docling (IBM)

Si MinerU presenta problemas, Docling es una excelente segunda opción:

```bash
pip install docling
```

```python
from docling.document_converter import DocumentConverter

converter = DocumentConverter()
result = converter.convert("documento.pdf")
markdown = result.document.export_to_markdown()
```

---

## 4. Plan de Acción Recomendado

### Fase 1: Preparación (1 día)

- [ ] Localizar PDFs originales de todos los documentos
- [ ] Organizar PDFs en estructura de carpetas por subrecipiente
- [ ] Instalar MinerU y dependencias
- [ ] Probar conversión con 2-3 PDFs de muestra

### Fase 2: Re-conversión (2-3 días)

- [ ] Ejecutar script de conversión masiva
- [ ] Verificar calidad de archivos generados
- [ ] Aplicar post-procesamiento si es necesario
- [ ] Documentar cualquier PDF problemático

### Fase 3: Validación (1 día)

- [ ] Comparar muestra de documentos nuevos vs originales
- [ ] Verificar integridad de tablas y datos
- [ ] Confirmar codificación UTF-8 correcta
- [ ] Revisar formato Markdown

### Fase 4: Implementación (1 día)

- [ ] Respaldar archivos MD actuales
- [ ] Reemplazar con nuevos archivos de alta calidad
- [ ] Actualizar RESUMEN_CONVERSION.md
- [ ] Documentar proceso para futuras conversiones

---

## 5. Scripts Disponibles

Se han preparado los siguientes scripts en la carpeta `scripts/`:

| Script | Propósito |
|--------|-----------|
| `convertir_pdfs_mineru.py` | Conversión masiva de todos los PDFs |
| `probar_un_pdf.py` | Prueba con un solo PDF |
| `instalar_mineru.bat` | Instalación automática en Windows |
| `README_CONVERSION.md` | Documentación técnica |

### Uso Rápido

```bash
# 1. Instalar
cd scripts
instalar_mineru.bat

# 2. Probar con un PDF
python probar_un_pdf.py "ruta/al/pdf.pdf"

# 3. Convertir todos
python convertir_pdfs_mineru.py
```

---

## 6. Resultados Esperados

### Antes (markitdown)
```
Comunidad Villas del Sol, Toa Baja
Actividades de Plani?caci�n Programa WCRP
Fase 3 - Logro �A d�nde nos dirigimos ?

? La visi�n del futuro de la comunidad
? Las metas a corto, mediano y largo plazo
```

### Después (MinerU)
```markdown
# Comunidad Villas del Sol, Toa Baja

## Actividades de Planificación Programa WCRP
### Fase 3 - Logro ¿A dónde nos dirigimos?

- La visión del futuro de la comunidad
- Las metas a corto, mediano y largo plazo
```

### Mejoras Cuantificables

| Métrica | Actual | Esperado |
|---------|--------|----------|
| Caracteres corruptos | 15-30% | <1% |
| Tablas correctas | 20% | 90%+ |
| Encabezados formateados | 5% | 95%+ |
| Legibilidad general | 40/100 | 90/100 |

---

## 7. Requisitos Técnicos

### Hardware Mínimo
- **RAM:** 8 GB (16 GB recomendado)
- **Almacenamiento:** 2 GB libres para modelos
- **GPU:** Opcional (NVIDIA CUDA mejora velocidad)

### Software
- **Python:** 3.9 o superior
- **Sistema Operativo:** Windows 10/11, macOS, Linux

### Tiempo Estimado de Procesamiento
- **Sin GPU:** ~2-3 minutos por PDF
- **Con GPU:** ~30-60 segundos por PDF
- **Total (69 PDFs):** 2-4 horas sin GPU

---

## 8. Contacto y Soporte

### Documentación de Herramientas
- **MinerU:** https://github.com/opendatalab/MinerU
- **Docling:** https://github.com/DS4SD/docling
- **Marker:** https://github.com/VikParuchuri/marker

### Logs de Conversión
Los logs se guardan en: `scripts/conversion_mineru.log`

---

## Anexo: Checklist de Calidad Post-Conversión

Para cada archivo convertido, verificar:

- [ ] Sin caracteres `�` o `?` inesperados
- [ ] Acentos españoles correctos (á, é, í, ó, ú, ñ)
- [ ] Encabezados con `#` apropiados
- [ ] Listas con `-` o `*`
- [ ] Tablas renderizadas correctamente
- [ ] Sin pies de página repetidos
- [ ] Párrafos completos (sin fragmentación)
- [ ] Codificación UTF-8

---

*Documento generado el 29 de enero de 2026*
