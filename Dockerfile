FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

RUN useradd -m -u 1000 appuser

RUN mkdir -p /data && chown appuser:appuser /data

USER appuser

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]
