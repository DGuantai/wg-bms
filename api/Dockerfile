FROM python:3.11-slim

# I set these for better container behavior/logging
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# I install dependencies first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# I copy the app code
COPY . .

# I run uvicorn in a way that works in containers + ACA
# - bind to 0.0.0.0 so traffic can reach it
# - use PORT env var (defaults to 8000 if not set)
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000} --reload"]
