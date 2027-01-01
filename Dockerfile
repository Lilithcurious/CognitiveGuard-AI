FROM python:3.12-slim
WORKDIR /app
COPY app.py engine.py example.json ./
USER 65534:65534
EXPOSE 8000
CMD ["python", "app.py", "--serve", "--host", "0.0.0.0"]
