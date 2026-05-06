#!/bin/bash

# FHIR Medical API - Startup Script for Linux/Mac

echo ""
echo "========================================"
echo "FHIR Medical API - Startup"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt -q

# Run migrations
echo "Running database migrations..."
python manage.py makemigrations fhir_api
python manage.py migrate

# Create superuser if needed
echo ""
echo "Database setup complete!"
echo ""

read -p "Create superuser? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    python manage.py createsuperuser
fi

# Run server
echo ""
echo "Starting Django development server on http://localhost:8000"
echo "Press Ctrl+C to stop"
echo ""
python manage.py runserver
