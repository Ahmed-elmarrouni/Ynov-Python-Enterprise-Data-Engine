FROM python:3.9-slim

WORKDIR /app

# Install system dependencies for psycopg2
RUN apt-get update && apt-get install -y libpq-dev gcc && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml .
RUN pip install .

COPY . .

# Requirement: Repository must run with docker-compose up [cite: 34]
CMD ["python", "src/datapipeline/cli.py"]