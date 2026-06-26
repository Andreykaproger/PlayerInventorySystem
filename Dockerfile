FROM python:3.13-slim
WORKDIR /app
COPY requirenments.txt .
RUN pip install --no-cache-dir -r requirenments.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]