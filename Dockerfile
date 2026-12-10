FROM python:3.12-slim AS base

WORKDIR /app

RUN pip install pytest

COPY calculator.py .
COPY batch_calculator.py .
COPY batch_runner.py .
COPY test_batch_calculator.py .
COPY test_calculator.py .

COPY data/ ./data/


# Run tests
FROM base AS test

RUN pytest -v


# Production image
FROM test AS production

ENTRYPOINT ["python", "batch_runner.py"]