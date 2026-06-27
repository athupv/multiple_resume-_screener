FROM python:3.10-slim

WORKDIR /app

# Install system compilation dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

# Install python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Prefetch spaCy lightweight English NER model
RUN python -m spacy download en_core_web_sm

COPY . .

# Ensure directory permissions and paths
RUN mkdir -p uploads/resumes uploads/job_descriptions

# Set environment variables for container binding
ENV HOST=0.0.0.0
ENV PORT=8000

EXPOSE 8000

CMD ["python", "run.py"]
