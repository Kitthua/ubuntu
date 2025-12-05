FROM ubuntu:22.04

LABEL maintainer="AI Server Management Team"
LABEL description="AI-Enhanced Ubuntu Server Management System"

# Update system
RUN apt-get update && apt-get upgrade -y && \
    apt-get install -y \
    python3.10 \
    python3-pip \
    python3-venv \
    curl \
    wget \
    git \
    && rm -rf /var/lib/apt/lists/*

# Create app directory
WORKDIR /app

# Copy project files
COPY . .

# Create virtual environment
RUN python3 -m venv venv

# Install Python dependencies
RUN . venv/bin/activate && \
    pip install --upgrade pip setuptools && \
    pip install -r requirements.txt

# Expose API port
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:5000/api/system/status || exit 1

# Run the application
CMD ["/bin/bash", "-c", "source venv/bin/activate && python3 src/main.py"]
