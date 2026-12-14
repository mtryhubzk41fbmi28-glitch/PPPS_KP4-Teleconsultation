FROM python:3.12-slim
WORKDIR /app
COPY main.py teleconsultation.py ./
CMD ["python", "main.py"]