@echo off
echo ============================================
echo INSTALACION DE MINERU PARA CONVERSION DE PDFs
echo ============================================
echo.

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no esta instalado o no esta en PATH
    echo Descarga Python desde: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/4] Actualizando pip...
python -m pip install --upgrade pip

echo.
echo [2/4] Instalando MinerU (magic-pdf)...
echo Esto puede tomar varios minutos...
pip install magic-pdf[full]

echo.
echo [3/4] Instalando dependencias adicionales...
pip install pathlib
pip install tqdm

echo.
echo [4/4] Verificando instalacion...
magic-pdf --version

if errorlevel 1 (
    echo.
    echo ADVERTENCIA: La verificacion fallo.
    echo Intenta cerrar y abrir una nueva terminal.
) else (
    echo.
    echo ============================================
    echo INSTALACION COMPLETADA EXITOSAMENTE
    echo ============================================
)

echo.
echo Proximos pasos:
echo 1. Coloca tus PDFs en la carpeta: PDFs\
echo 2. Ejecuta: python convertir_pdfs_mineru.py
echo.
pause
