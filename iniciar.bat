@echo off
setlocal
cd /d "%~dp0"

echo ============================================
echo   Portal DSM Padre Las Casas - Inicio
echo ============================================
echo.

set "NUEVA_BD=0"
if not exist "db.sqlite3" set "NUEVA_BD=1"

if not exist ".venv\Scripts\python.exe" (
    echo Creando entorno virtual...
    python -m venv .venv
    if errorlevel 1 goto :error
)

call .venv\Scripts\activate.bat

echo Instalando dependencias...
python -m pip install -r requirements.txt
if errorlevel 1 goto :error

echo Aplicando migraciones...
python manage.py migrate
if errorlevel 1 goto :error

if "%NUEVA_BD%"=="1" (
    echo Base de datos nueva: cargando datos de prueba...
    python manage.py seed_datos
    if errorlevel 1 goto :error
)

echo.
echo ============================================
echo   Listo. Abre: http://localhost:8000
echo   Para detener el servidor: Ctrl+C
echo ============================================
echo.

python manage.py runserver 0.0.0.0:8000
goto :eof

:error
echo.
echo Ha ocurrido un error. Revisa el mensaje anterior.
pause
exit /b 1
