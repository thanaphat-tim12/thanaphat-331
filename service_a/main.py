import threading          # ใช้สำหรับรันหลายงานพร้อมกัน (multi-threading)
import uvicorn            # ASGI server สำหรับรัน FastAPI
from fastapi import FastAPI  # ตัว framework FastAPI

from grpc_server import serve  # import ฟังก์ชันที่ใช้รัน gRPC server

# สร้าง FastAPI application
app = FastAPI()

# สร้าง endpoint สำหรับ health check
# เมื่อเรียก http://localhost:8000/ จะได้ข้อความนี้กลับมา
@app.get("/")
def read_root():
    return {"message": "FastAPI is running alongside gRPC server!"}

# ฟังก์ชันสำหรับรัน gRPC server
def start_grpc_server():
    serve()  # เรียกฟังก์ชัน serve() จาก grpc_server.py

if __name__ == "__main__":
    # สร้าง thread ใหม่เพื่อรัน gRPC server แบบ background
    # daemon=True หมายถึง เมื่อ FastAPI หยุดทำงาน thread นี้จะหยุดตาม
    grpc_thread = threading.Thread(
        target=start_grpc_server,
        daemon=True
    )
    grpc_thread.start()  # เริ่มรัน gRPC server

    # รัน FastAPI server ด้วย uvicorn
    # host="0.0.0.0" คือรับ request จากทุก IP
    # port=8000 คือพอร์ตที่ FastAPI ใช้งาน
    uvicorn.run(app, host="0.0.0.0", port=8000)
