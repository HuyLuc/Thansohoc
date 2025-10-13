# Streamlit UI
# app/ui/streamlit_app.py
import streamlit as st
from src.chatbot.bot import NumerologyChatbot
import os

st.set_page_config(page_title="Thần Số Học AI", page_icon="🔮")

# Initialize
if 'chatbot' not in st.session_state:
    st.session_state.chatbot = NumerologyChatbot(
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )
if 'messages' not in st.session_state:
    st.session_state.messages = []

st.title("🔮 Chatbot Thần Số Học AI")

# Sidebar - User info
with st.sidebar:
    st.header("Thông tin của bạn")
    name = st.text_input("Họ và tên đầy đủ")
    birthdate = st.text_input("Ngày sinh (dd/mm/yyyy)")
    
    if st.button("Phân tích"):
        if name and birthdate:
            user_info = st.session_state.chatbot.set_user_info(name, birthdate)
            st.success("Đã lưu thông tin!")
            st.json(user_info)

# Chat interface
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Hỏi về thần số học..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        response = st.session_state.chatbot.chat(prompt)
        st.markdown(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})