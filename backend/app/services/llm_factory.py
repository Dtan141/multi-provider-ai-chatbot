import os
from fastapi import HTTPException
from app.services.providers.base import BaseProvider
from app.services.providers.gemini import GeminiProvider
from app.services.providers.groq import GroqProvider
from app.services.providers.huggingface import HuggingFaceProvider

class LLMFactory:
    @staticmethod
    def get_provider(provider_id: str, model_name: str = None) -> BaseProvider:
        provider_id = provider_id.lower()
        
        if provider_id == "gemini":
            api_key = os.getenv("GEMINI_API_KEY")
            target_model = model_name or "gemini-2.5-flash"
            return GeminiProvider(model_name=target_model, api_key=api_key)
            
        elif provider_id == "groq":
            api_key = os.getenv("GROQ_API_KEY")
            target_model = model_name or "llama-3.1-8b-instant"
            return GroqProvider(model_name=target_model, api_key=api_key)
            
        elif provider_id == "huggingface":
            api_key = os.getenv("HF_TOKEN")
            # Nên chọn các mô hình dạng Instruct hoặc Chat
            target_model = model_name or "meta-llama/Meta-Llama-3-8B-Instruct"
            return HuggingFaceProvider(model_name=target_model, api_key=api_key)
            
        else:
            raise HTTPException(status_code=400, detail=f"Provider '{provider_id}' không được hỗ trợ.")