#!/usr/bin/env bash
# Uso desde macOS/Linux:  bash iniciar.sh
set -e
cd "$(dirname "$0")"

echo "============================================"
echo "  Portal DSM Padre Las Casas - Inicio"
echo "============================================"

NUEVA_BD=0
[ -f db.sqlite3 ] || NUEVA_BD=1

if [ ! -d ".venv" ]; then
  echo "Creando entorno virtual..."
  python3 -m venv .venv
fi

. .venv/bin/activate

echo "Instalando dependencias..."
python -m pip install -r requirements.txt

echo "Aplicando migraciones..."
python manage.py migrate

if [ "$NUEVA_BD" = "1" ]; then
  echo "Base de datos nueva: cargando datos de prueba..."
  python manage.py seed_datos
fi

echo ""
echo "============================================"
echo "  Listo. Abre: http://localhost:8000"
echo "  Para detener el servidor: Ctrl+C"
echo "============================================"
echo ""

python manage.py runserver 0.0.0.0:8000
