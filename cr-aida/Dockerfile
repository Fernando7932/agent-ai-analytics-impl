# Dockerfile for AIDA FastAPI Agent - Cloud Run Optimized
FROM python:3.12-slim

# Install uv for fast package management
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Set working directory
WORKDIR /app

# Copy dependency files
COPY requirements.txt ./

RUN pip install -r requirements.txt

# Copy application code
COPY . .

# Set environment variables for Cloud Run
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PORT=8080

# Expose port 8080 (Cloud Run default)
EXPOSE 8080

# Run FastAPI with uvicorn
CMD ["uvicorn", "app:app", \
     "--host", "0.0.0.0", \
     "--port", "8080", \
     "--workers", "1", \
     "--timeout-keep-alive", "75", \
     "--log-level", "info"]