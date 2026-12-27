#!/bin/sh

# Exit on error
set -e

# Apply database migrations
echo "Apply database migrations"
python manage.py migrate --noinput

# Nginx serves this folder from the host
echo "Collect static files"
python manage.py collectstatic --noinput

# Run the server
exec "$@"
