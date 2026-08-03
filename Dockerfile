FROM python:3.11-slim
WORKDIR /app/script_dockerize
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY fast_hellow.py .  

CMD ["python", "fast_hellow.py"]