# Imagen del servicio API (Python Flask)
FROM python:3.12-slim

# Evita archivos .pyc y buffer de salida (logs inmediatos)
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

WORKDIR /app

# Instalar dependencias primero (aprovecha la caché de capas)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código y ejecutar con un usuario sin privilegios
COPY src/ .
RUN useradd --create-home appuser
USER appuser

# Puerto interno (no se publica en el equipo anfitrión)
EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
