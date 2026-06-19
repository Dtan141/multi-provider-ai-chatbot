from typing import AsyncGenerator, List
from huggingface_hub import AsyncInferenceClient
from app.services.providers.base import BaseProvider
from app.models.chat import Message

class HuggingFaceProvider(BaseProvider):
    def __init__(self, model_name: str, api_key: str):
        super().__init__(model_name, api_key)
        # Khởi tạo client kết nối với Hugging Face Hub
        self.client = AsyncInferenceClient(model=self.model_name, token=self.api_key)

    def _format_messages(self, messages: List[Message]) -> List[dict]:
        """Hugging Face Inference API hỗ trợ chuẩn role/content cho các mô hình Instruct/Chat"""
        return [{"role": msg.role, "content": msg.content} for msg in messages]

    async def generate_stream(self, messages: List[Message]) -> AsyncGenerator[str, None]:
        formatted_messages = self._format_messages(messages)
        
        # Gọi chat completion. Một số mô hình cần giới hạn max_tokens để tránh lỗi
        stream = await self.client.chat_completion(
            messages=formatted_messages,
            stream=True,
            max_tokens=1024 
        )
        
        async for chunk in stream:
            # Cấu trúc trả về của InferenceClient giống hệt OpenAI/Groq
            content = chunk.choices[0].delta.content
            if content is not None:
                yield content