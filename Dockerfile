FROM python:3.12-slim
WORKDIR /app
COPY app/main.py .
RUN useradd -r appuser
USER appuser
EXPOSE 8080
CMD ["python", "main.py"]
