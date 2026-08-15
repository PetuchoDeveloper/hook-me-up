#Build stage
FROM python:3.14.7-slim-trixie AS builder

ARG REQUIREMENTS_FILE=requirements/requirements.txt

WORKDIR /app

#Build time dependencies 
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

#Python venv
RUN python -m venv /opt/venv

ENV PATH="/opt/venv/bin:$PATH"

COPY requirements ./requirements

RUN case "$REQUIREMENTS_FILE" in \
      *.txt) pip install --no-cache-dir -r "$REQUIREMENTS_FILE" ;; \
    esac

# Runtime stage
FROM python:3.14.7-slim-trixie AS runtime

ARG DJANGO_SETTINGS_MODULE=hmu.settings

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq5 \
    curl \
    wget \
    procps \
    netcat-openbsd \
    libpango-1.0-0 \
    libpangocairo-1.0-0 \
    libcairo2 \
    libgdk-pixbuf-xlib-2.0-0 \
    libffi-dev \
    shared-mime-info \
    && rm -rf /var/lib/apt/lists/*

# Copy virtual environment from builder
COPY --from=builder /opt/venv /opt/venv

ENV PATH="/opt/venv/bin:$PATH"

# Create non-root user for security
RUN useradd --create-home --shell /bin/bash appuser

# Copy app code
COPY --chown=appuser:appuser . .

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DJANGO_SETTINGS_MODULE=${DJANGO_SETTINGS_MODULE}

# Create writable runtime directories before dropping privileges. Named Docker
# volumes inherit these ownership bits when first initialized.
RUN mkdir -p /app/staticfiles /app/media /app/logs && \
    chown -R appuser:appuser /app/staticfiles /app/media /app/logs

RUN mkdir -p /app/staticfiles /app/media /app/logs && \
    chown -R appuser:appuser /app/staticfiles /app/media /app/logs

# Entrypoint script
RUN chmod +x /app/docker-entrypoint.sh
    
USER appuser

EXPOSE 8000

ENTRYPOINT ["/app/docker-entrypoint.sh"]
CMD ["hmu.wsgi:application"]