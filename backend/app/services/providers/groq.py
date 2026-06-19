from typing import AsyncGenerator, List
from groq import AsyncGroq
from app.services.providers.base import BaseProvider
from app.models.chat import Message

class GroqProvider(BaseProvider):
    def __init__(self, model_name: str, api_key: str):
        super().__init__(model_name, api_key)
        # Sử dụng Async client để xử lý bất đồng bộ
        self.client = AsyncGroq(api_key=self.api_key)

    def _format_messages(self, messages: List[Message]) -> List[dict]:
        """Groq sử dụng chuẩn role/content tương tự OpenAI"""
        return [{"role": msg.role, "content": msg.content} for msg in messages]

    async def generate_stream(self, messages: List[Message]) -> AsyncGenerator[str, None]:
        formatted_messages = self._format_messages(messages)
        
        # Gọi API tạo chat completion với stream=True
        stream = await self.client.chat.completions.create(
            messages=formatted_messages,
            model=self.model_name,
            stream=True,
        )
        
        # Lặp qua từng chunk dữ liệu trả về theo thời gian thực
        async for chunk in stream:
            # Lấy nội dung text từ delta object của Groq
            content = chunk.choices[0].delta.content
            if content is not None:
                yield content