from abc import ABC, abstractmethod
from typing import AsyncGenerator, List
from app.models.chat import Message # Pydantic model đã định nghĩa ở phần trước

class BaseProvider(ABC):
    def __init__(self, model_name: str, api_key: str):
        self.model_name = model_name
        self.api_key = api_key

    @abstractmethod
    async def generate_stream(self, messages: List[Message]) -> AsyncGenerator[str, None]:
        """
        Nhận vào lịch sử tin nhắn chuẩn hóa và liên tục yield ra các chunk text (string).
        """
        pass