FROM python:3.11-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN pip install --no-cache-dir flask==3.0.3 sqlite-utils==3.37.2
COPY app.py /app/app.py
EXPOSE 5000
CMD ["python", "app.py"]
