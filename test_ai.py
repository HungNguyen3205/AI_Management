import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

try:
    # Thử với tên model chính xác từ danh sách của bạn
    response = client.models.generate_content(
        model="models/gemini-flash-latest", 
        contents="Xin chào"
    )
    print("✅ THÀNH CÔNG! AI trả lời:", response.text)
except Exception as e:
    print("❌ VẪN LỖI:")
    print(e)