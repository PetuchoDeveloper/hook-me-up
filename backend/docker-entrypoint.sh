#!/bin/bash

set -euo pipefail

echo "Hooking Up your API..."

if [ $DATABASE_URL ]; then 
    echo "Hello database, are you there?"
    #python manage.py wait_for_db
fi

python manage.py migrate --noinput
python manage.py collectstatic --noinput

exec gunicorn --bind 0.0.0.0:8000 \
     --workers "${GUICORN_WORKERS:-4}" \
     --threads "${GUNICORN_THREADS:-2}" \
     "$@"