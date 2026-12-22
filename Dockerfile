FROM python:3.12-slim
# Envia logs diretamente e evita cache de bytecode no contêiner.
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
COPY app.py .
# Usa um UID sem privilégios e uma porta acima de 1024.
USER 10001:10001
EXPOSE 8000
CMD ["python", "app.py"]
