# Use Python 3.9 slim image as base
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy requirements files
COPY requirements.txt requirements-supabase.txt ./

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir -r requirements-supabase.txt

# Copy the rest of the application code
COPY . .

# Expose the ports
EXPOSE 5005 5055

# By default, run the Rasa server
CMD ["rasa", "run", "--model", "models/20250810-125053-stubborn-condenser.tar.gz", "--port", "5005", "--host", "0.0.0.0"]