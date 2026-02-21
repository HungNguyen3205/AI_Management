import streamlit as st
import requests

st.set_page_config(page_title="🍽️ Gợi ý món ăn AI", page_icon="🍜")

st.title("🍜 Chat gợi ý món ăn")

API_URL = "http://localhost:8000/chat/food"

if "messages" not in st.session_state:
    st.session_state.messages = []

# Hiển thị lịch sử chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Ô nhập chat
user_input = st.chat_input("Hôm nay bạn muốn ăn gì?")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    # Gọi API
    res = requests.post(API_URL, json={"message": user_input})

    if res.status_code == 200:
        try:
            data = res.json()
            reply = data.get("reply", "❌ AI không trả lời")
        except Exception:
            reply = f"❌ Không đọc được JSON: {res.text}"
    else:
        reply = f"❌ Lỗi API {res.status_code}: {res.text}"


    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

    with st.chat_message("assistant"):
        st.write(reply)
