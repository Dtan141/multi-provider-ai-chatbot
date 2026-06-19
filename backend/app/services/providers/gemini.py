import google.generativeai as genai
from typing import AsyncGenerator, List
from app.services.providers.base import BaseProvider
from app.models.chat import Message

class GeminiProvider(BaseProvider):
    def __init__(self, model_name: str, api_key: str):
        super().__init__(model_name, api_key)
        genai.configure(api_key=self.api_key)
        self.client = genai.GenerativeModel(self.model_name)

    def _format_messages(self, messages: List[Message]) -> List[dict]:
        """Chuyển đổi role từ chuẩn nội bộ sang chuẩn của Gemini"""
        gemini_messages = []
        for msg in messages:
            # Gemini sử dụng role 'user' và 'model'
            role = "model" if msg.role == "assistant" else "user"
            gemini_messages.append({"role": role, "parts": [msg.content]})
        return gemini_messages

    async def generate_stream(self, messages: List[Message]) -> AsyncGenerator[str, None]:
        formatted_messages = self._format_messages(messages)
        
        # Gọi API stream bất đồng bộ
        response = await self.client.generate_content_async(
            formatted_messages, 
            stream=True
        )
        
        async for chunk in response:
            if chunk.text:
                yield chunk.text