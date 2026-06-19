from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import uuid
import json

from app.core.redis import get_session, save_session
from app.models.chat import Message
from app.services.llm_factory import LLMFactory

router = APIRouter(prefix="/api/chat", tags=["Chat"])

# Schema cho đầu vào từ Frontend
class ChatRequest(BaseModel):
    session_id: str
    provider_id: str  # "gemini", "groq", "huggingface"
    model_name: str = None
    message: str

@router.post("/stream")
async def chat_stream(request: ChatRequest):
    # 1. Lấy lịch sử chat từ Redis
    session = await get_session(request.session_id)
    
    # 2. Tạo tin nhắn mới của User và lưu vào session
    user_msg = Message(
        message_id=str(uuid.uuid4()),
        role="user",
        content=request.message
    )
    session.messages.append(user_msg)
    await save_session(session) # Lưu ngay để giữ state an toàn
    
    # 3. Khởi tạo Provider thông qua Factory
    try:
        provider = LLMFactory.get_provider(request.provider_id, request.model_name)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    # 4. Định nghĩa Generator cho SSE
    async def event_generator():
        full_ai_content = ""
        try:
            # Truyền mảng session.messages vào cho Provider
            async for chunk in provider.generate_stream(session.messages):
                full_ai_content += chunk
                # Chuẩn SSE yêu cầu format: data: {nội_dung}\n\n
                # Dùng json.dumps để an toàn với các ký tự xuống dòng trong chunk
                yield f"data: {json.dumps({'chunk': chunk})}\n\n"
        
        finally:
            # Block finally này chạy khi stream kết thúc (hoặc ngắt kết nối)
            # 5. Lưu toàn bộ câu trả lời của AI vào Redis
            if full_ai_content:
                ai_msg = Message(
                    message_id=str(uuid.uuid4()),
                    role="assistant",
                    content=full_ai_content,
                    provider=request.provider_id,
                    model=provider.model_name
                )
                session.messages.append(ai_msg)
                await save_session(session)
                
            # Báo hiệu kết thúc stream cho Frontend
            yield "data: [DONE]\n\n"

    # Trả về Response theo chuẩn SSE
    return StreamingResponse(event_generator(), media_type="text/event-stream")