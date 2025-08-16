# Use Python 3.9 to ensure compatibility with pinned dependencies
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PATH="/app/.venv/bin:$PATH"

WORKDIR /app

# Install system dependencies (optional, minimal)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Create a virtual environment inside the image to respect venv preference
RUN python -m venv /app/.venv

# Copy dependency file and install
COPY requirements.txt ./
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy application code
COPY main.py ./
COPY start.sh ./

# Make start script executable
RUN chmod +x start.sh

# Expose default port (Railway will set $PORT at runtime)
EXPOSE 8000

# Run the app via the start script that honors $PORT
CMD ["./start.sh"]
