# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONUNBUFFERED True
ENV APP_HOME /app
WORKDIR $APP_HOME

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

 # Copy application source, templates, and static files.
 # This is more explicit and robust than 'COPY . .' and avoids
 # copying unnecessary build artifacts into the container.
COPY app.py .
COPY templates/ templates/
COPY static/ static/

# Run the web service on container startup.
# Gunicorn is a production-ready WSGI server.
# The :app part refers to the 'app' Flask instance in app.py
# The PORT environment variable is automatically set by Cloud Run.
CMD exec gunicorn --bind :$PORT --workers 1 --threads 8 --timeout 0 app:app
