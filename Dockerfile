# 1. Downloads/uses the Python base image
FROM python:3.15-slim

USER root
RUN apt-get update && \
    apt-get install -y iputils-ping && \
    rm -rf /var/lib/apt/lists/*
# 2. Creates and selects /app as a working directory inside the container
WORKDIR /app

# Declare the build argument (optional default value)
ARG APP_VERSION=1.0.0

# Persist it as a runtime environment variable so os.getenv() can read it
ENV APP_VERSION=${APP_VERSION}

# 3. Copy dependency file
COPY requirements.txt .

# 4. Install dependencies (Flask) during the build
RUN pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
# 5. Copies our Python application
COPY app.py .

# 6. Create a dedicated non-root user
RUN useradd --create-home appuser \
    && chown -R appuser:appuser /app

# 7. Switch to non-oot user
USER appuser

# 8. Document the application port
EXPOSE 5000

# 9. Default startup command, starts Flask when the container runs
CMD ["python", "app.py"]

# FROM python:3.12-slim

# WORKDIR /app

# COPY requirements.txt .

# RUN pip install --no-cache-dir -r requirements.txt

# RUN mkdir -p /app/results

# COPY tests/ ./tests/

# CMD ["pytest", "tests", "-v"]