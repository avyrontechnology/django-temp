#!/bin/bash

echo $'\n#----------------- Hello X. -----------------#\n'

# Creating log folder
echo "Creating log directory....."
mkdir -p -- "/var/log/FMGEADDA_SERVICE"

# Change to the project directory
cd fmgeadda

# Start Celery worker in the background (without detach mode)
# echo "Starting Celery worker....."
# run a worker :)
# celery -A fmgeadda worker -l debug --concurrency 10 -E --detach -f /var/log/FMGEADDA_SERVICE/celery.logs
# celery -A fmgeadda worker -l debug --detach -f /var/log/FMGEADDA_SERVICE/celery.log


# echo "Starting Celery beat....."
# celery -A fmgeadda beat  --loglevel=debug --scheduler django_celery_beat.schedulers:DatabaseScheduler --detach -f /var/log/FMGEADDA_SERVICE/celery-beat.log

# Run collectstatic
python manage.py collectstatic --noinput

# Start the server
echo "Starting server....."
gunicorn fmgeadda.wsgi:application --worker-class sync --workers=5 --threads=2 --access-logfile '-' --error-logfile '-' --bind 0.0.0.0:8000 --timeout 600