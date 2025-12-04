FROM python:3.11-slim

WORKDIR /app

# Install system dependencies for fast redis drivers
RUN apt-get update && apt-get install -y gcc

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/

# We don't set CMD here because we will override it in K8s
# to run either API or Worker using the same image