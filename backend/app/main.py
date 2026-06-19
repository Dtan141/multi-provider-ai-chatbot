from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import chat
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Multi-Provider AI Chatbot")

# Cấu hình CORS cho React Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Trong production nên sửa thành tên miền thật
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Đăng ký Router
app.include_router(chat.router)

@app.get("/")
def read_root():
    return {"status": "ok", "message": "Backend is running"}