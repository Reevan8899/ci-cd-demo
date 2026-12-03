FROM python:3.11-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
COPY app ./app
USER 10001:10001
ENTRYPOINT ["python", "-m", "app"]
CMD ["--help"]
