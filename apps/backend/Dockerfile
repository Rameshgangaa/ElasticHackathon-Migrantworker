FROM python:3.12-slim

WORKDIR /app

RUN python -m pip install --upgrade pip setuptools wheel
COPY apps/backend/pyproject.toml .
COPY apps/backend/ .
COPY prompts ./prompts
RUN pip install --no-cache-dir -e .

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
