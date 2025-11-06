
FROM python:3.10-slim
WORKDIR /workspace

# Avoid interactive tzdata
ENV DEBIAN_FRONTEND=noninteractive

RUN pip install --no-cache-dir fastapi uvicorn pydantic[dotenv] python-multipart

COPY ./ /workspace/

# Prepare directories
RUN mkdir -p /workspace/projects /workspace/assets

EXPOSE 5000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "5000"]
