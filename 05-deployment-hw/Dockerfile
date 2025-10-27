FROM agrigorev/zoomcamp-model:2025

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY main_docker.py .

EXPOSE 8000

CMD ["uvicorn", "main_docker:app", "--host", "0.0.0.0", "--port", "8000"]
