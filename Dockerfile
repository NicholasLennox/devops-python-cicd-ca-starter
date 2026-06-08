FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml .

# Only install production dependencies (no testing)
RUN pip install --no-cache-dir -e .

COPY . .

EXPOSE 8000

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "1", "wsgi:app"]