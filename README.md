# Multi-Provider AI Chatbot

Một ứng dụng chatbot AI hiện đại cho phép người dùng trò chuyện với nhiều mô hình ngôn ngữ (LLM) khác nhau (Gemini, Groq, Hugging Face) thông qua giao diện web thời gian thực.

## Công nghệ sử dụng
- **Backend:** Python, FastAPI, Redis (Async), Pydantic.
- **Frontend:** React, Vite, Tailwind CSS (hoặc CSS thuần), Lucide React.
- **AI Integration:** Google Generative AI SDK, Groq SDK, Hugging Face Hub.
- **Giao thức:** Server-Sent Events (SSE) để truyền dữ liệu thời gian thực.

## Cấu trúc dự án
```text
├── backend/
│   ├── app/
│   │   ├── core/           # Cấu hình Redis
│   │   ├── models/         # Định nghĩa Pydantic schemas
│   │   ├── routers/        # API Endpoints
│   │   └── services/       # Factory Pattern cho các AI Providers
│   └── main.py             # Entry point của ứng dụng
├── frontend/               # React application
└── .env                    # Lưu API Keys (Không đẩy lên Git)
```

## Cách chạy dự án
1. Cấu hình Backend:
- **environment**: Tạo file .env và điền keys:
    + GEMINI_API_KEY=your_key
    + GROQ_API_KEY=your_key
    + HF_TOKEN=your_token

- **Chạy server**: uvicorn app.main:app --reload --port 8001

2. Cấu hình Frontend:
- Di chuyển vào thư mục frontend: cd frontend
- Cài đặt dependency: npm install
- Chạy server: npm run dev