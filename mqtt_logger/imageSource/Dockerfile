FROM python:alpine
RUN pip install paho-mqtt
COPY src /app
WORKDIR /app

CMD ["python", "-u", "mqtt_logger.py"]
