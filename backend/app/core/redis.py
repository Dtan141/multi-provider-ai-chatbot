import json
import redis.asyncio as redis
from typing import Optional
from app.models.chat import ChatSession
import os

# Khởi tạo kết nối Redis (có thể thay bằng URL thực tế của bạn)
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
redis_client = redis.from_url(REDIS_URL, decode_responses=True)

# Thời gian sống của một session (ví dụ: 24 giờ)
SESSION_TTL = 86400 

async def get_session(session_id: str) -> ChatSession:
    """Lấy session từ Redis, nếu chưa có thì tạo mới"""
    key = f"chat:session:{session_id}"
    data = await redis_client.get(key)
    
    if data:
        # Pydantic tự động parse JSON string thành Object
        return ChatSession.model_validate_json(data)
    
    # Nếu chưa có, trả về session rỗng mới
    return ChatSession(session_id=session_id)

async def save_session(session: ChatSession):
    """Lưu session vào Redis và cập nhật lại TTL"""
    key = f"chat:session:{session.session_id}"
    # Pydantic chuyển Object thành JSON string
    data_json = session.model_dump_json()
    
    await redis_client.set(key, data_json, ex=SESSION_TTL)