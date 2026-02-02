# chore(docker): add dockerfile for time-based sqli lab
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 5021

CMD ["python", "app.py"]
