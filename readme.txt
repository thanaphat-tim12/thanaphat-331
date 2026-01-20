[Project Name]
Thanaphat Tasai 331 Microservices Project

[GitHub Link]
(Insert your GitHub repository link here)

[Project Tree]
.
├── docker-compose.yml
├── readme.txt
├── requirements.txt
├── service_a/                  # Service A: gRPC Server (+ HTTP Gateway)
│   ├── Dockerfile
│   ├── grpc_server.py          # gRPC Server Logic
│   ├── main.py                 # FastAPI App
│   └── proto/
│       └── user.proto          # Proto Definition
├── service_b/                  # Service B: gRPC Client (+ HTTP Service)
│   ├── Dockerfile
│   ├── grpc_client.py          # gRPC Client Logic
│   ├── main.py                 # FastAPI App
│   └── proto/
│       └── user.proto          # Proto Definition (Copy)
└── service_c/                  # Service C: Extra Service (REST)
    ├── Dockerfile
    └── main.py

[Description]
This project demonstrates a microservices architecture with 3 services, featuring REST and gRPC communication.

1. **Service A (gRPC Server)**:
   - hosted at `service_a`.
   - Exposes a gRPC Server on port 50051 (defined in `grpc_server.py`).
   - Also exposes an HTTP API on port 8000.

2. **Service B (gRPC Client)**:
   - hosted at `service_b`.
   - Uses `grpc_client.py` to communicate with Service A via gRPC.
   - Exposes an HTTP API on port 8001.
   - Endpoint `/user/{id}` triggers the gRPC call to Service A.

3. **Service C**:
   - hosted at `service_c`.
   - Simple REST service on port 8002.

[How to Run]
1. `docker-compose up --build`
2. Wait for services to start.

[Testing]
1. **Test gRPC Flow (B -> A)**:
   - Open browser: `http://localhost:8001/user/1`
   - You should see the user data returned by Service A.

2. **Check Service A**:
   - Open browser: `http://localhost:8000/`

3. **Check Service C**:
   - Open browser: `http://localhost:8002/`

[Notes]
- `requirements.txt` is located at the root and used by Docker builds.
- Protocol buffers (`user.proto`) are compiled during the Docker build process.
