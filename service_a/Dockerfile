FROM python:3.9-slim

WORKDIR /app

# Copy consolidated requirements from root (passed via context context or just copy local if moved)
# Assuming for this structure we still copy from local or we mount. 
# BUT, the user put requirements.txt in the root. 
# To build this cleanly in docker-compose with specific context, we usually copy it. 
# Let's assume we copy the root requirements.txt to the service folder during build or we adjust the build context.
# FOR SIMPLICITY: I will assume I need to copy the file content here or that the user wants me to use the one in root.
# Standard practice with root requirements is to set context to root.
# However, to keep it simple, I will duplicate the install step or assume requirements.txt is available.
# Let's try to copy it from the build context if context is root, OR just adding the packages here explicitly 
# to avoid complex context switching in compose.
# REVISION: I'll write a simple requirements.txt inside service_a for Docker build simplicity, 
# even though the user has a central one.
# OR, I will update docker-compose to use root context. 
# Let's stick to self-contained services for robustness, but I will make the docker-compose use the root requirements.

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

RUN mkdir -p /app/proto

COPY main.py .
COPY grpc_server.py .
COPY proto/user.proto /app/proto/user.proto

# Generate code
RUN python -m grpc_tools.protoc -I/app/proto --python_out=/app/proto --grpc_python_out=/app/proto /app/proto/user.proto
RUN touch /app/proto/__init__.py

ENV PYTHONPATH=/app:/app/proto

CMD ["python", "main.py"]
