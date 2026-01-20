from fastapi import FastAPI, HTTPException  # FastAPI framework และ exception สำหรับส่ง HTTP error
from grpc_client import get_user_info       # import ฟังก์ชันที่ใช้เรียก gRPC ไปยัง service_a

# สร้าง FastAPI application
app = FastAPI()

# สร้าง REST API endpoint
# รับ user_id จาก URL เช่น /user/1
@app.get("/user/{user_id}")
def read_user(user_id: int):
    # เรียก gRPC client เพื่อดึงข้อมูลผู้ใช้จาก service_a
    user_info = get_user_info(user_id)

    # ถ้า gRPC ส่ง error กลับมา (เช่น user ไม่พบ)
    if "error" in user_info:
        # แปลง gRPC error เป็น HTTP 404
        raise HTTPException(
            status_code=404,
            detail=user_info["error"]
        )
    
    # ถ้าพบผู้ใช้ ส่งข้อมูลกลับเป็น JSON
    return user_info

# จุดเริ่มต้นของโปรแกรม
if __name__ == "__main__":
    import uvicorn
    # รัน FastAPI server ที่ port 8001
    uvicorn.run(app, host="0.0.0.0", port=8001)
