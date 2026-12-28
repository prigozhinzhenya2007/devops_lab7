FROM python:3.12-slim

WORKDIR /app

ENV PIP_DEFAULT_TIMEOUT=120
ENV PYTHONPATH=/app/src

COPY pyproject.toml pdm.lock README.md requirements.txt ./
COPY src ./src

RUN pip install --no-cache-dir --break-system-packages --timeout 120 --retries 5 -r requirements.txt

CMD ["python3", "-m", "user_backend"]