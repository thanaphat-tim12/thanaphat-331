FROM python:3.9-slim

WORKDIR /app

# Using root requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

RUN mkdir -p /app/proto

COPY main.py .
COPY grpc_client.py .
COPY proto/user.proto /app/proto/user.proto

# Generate code
RUN python -m grpc_tools.protoc -I/app/proto --python_out=/app/proto --grpc_python_out=/app/proto /app/proto/user.proto
RUN touch /app/proto/__init__.py

ENV PYTHONPATH=/app:/app/proto

CMD ["python", "main.py"]
