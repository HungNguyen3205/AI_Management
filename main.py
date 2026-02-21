from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv
import os
import json
from google import genai
print("===== FILE MAIN MỚI ĐANG CHẠY =====")

# ================== LOAD ENV ==================
load_dotenv()

# ================== APP ==================
app = FastAPI(title="AI Food Service")

# Mount static folder
app.mount("/static", StaticFiles(directory="static"), name="static")

# ================== LOAD DATA ==================
with open("data/menu.json", "r", encoding="utf-8") as f:
    MENU = json.load(f)

# ================== MODELS ==================
class FoodRequest(BaseModel):
    message: str

# ================== GEMINI CLIENT ==================
def get_ai_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("❌ Thiếu GEMINI_API_KEY trong file .env")
    return genai.Client(api_key=api_key)

client = get_ai_client()

# ================== ROUTES ==================

# Trang chủ -> Shop
@app.get("/")
def home():
    path = os.path.join(os.getcwd(), "static", "Shop", "index.html")
    return FileResponse(path)

@app.get("/chatbox")
def chatbox():
    path = os.path.join(os.getcwd(), "static", "Chatbox", "index.html")
    return FileResponse(path)

# API lấy menu (cho shop gọi)
@app.get("/menu")
def get_menu():
    return MENU

# API Chat
@app.post("/chat/food")
def chat_food(req: FoodRequest):
    msg = req.message.lower()

    # 1️⃣ XEM MENU
    if any(k in msg for k in ["menu", "thực đơn"]):
        return {
            "type": "menu",
            "reply": "Dạ, Bếp Việt có các món sau ạ:",
            "items": MENU
        }

    # 2️⃣ GỢI Ý
    if any(k in msg for k in ["ăn gì", "hôm nay", "gợi ý"]):
        return {
            "type": "suggest",
            "reply": "Dạ, hôm nay Bếp Việt gợi ý cho quý khách:",
            "items": MENU[:3]
        }

    # 3️⃣ AI TƯ VẤN
    prompt = f"""
Bạn là trợ lý ẩm thực của nhà hàng Bếp Việt.
Luôn chào khách bằng: "Dạ, Bếp Việt xin chào!"
Khách hỏi: {req.message}
Trả lời ngắn gọn, lịch sự, chỉ nói về đồ ăn.
"""

    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash",  # model mới ổn định
            contents=prompt
        )

        reply_text = response.text

        return {
            "type": "chat",
            "reply": reply_text,
            "items": []
        }

    except Exception as e:
        print("Gemini Error:", e)
        return {
            "type": "chat",
            "reply": "⚠️ Hệ thống đang bận, vui lòng thử lại sau",
            "items": []
        }
