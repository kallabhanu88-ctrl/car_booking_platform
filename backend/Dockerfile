# Use a Debian-based Python image (more packages preinstalled)
FROM python:3.11-bullseye

# Set working directory
WORKDIR /app

# Install system dependencies (including distutils for Flower)
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-distutils \
    build-essential \
    gcc \
    libpq-dev \
    curl \
    libcairo2-dev \
    libpango1.0-dev \
    libgdk-pixbuf2.0-dev \
    libffi-dev \
    shared-mime-info \
    git \
    fonts-liberation \
    poppler-utils \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install --no-cache-dir --break-system-packages -r requirements.txt

# Install Flower explicitly
RUN pip install --no-cache-dir flower

# Copy backend code
COPY . .

# Expose FastAPI port
EXPOSE 8000

# Default command (for backend; override in Docker Compose for Celery/Flower)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
