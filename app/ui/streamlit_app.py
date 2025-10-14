"""
Streamlit UI với quản lý API Keys và Model linh động
"""
import streamlit as st
import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.llm.api_key_manager import APIKeyManager
from src.llm.model_manager import ModelManager
from src.chatbot.bot import NumerologyChatbot


def init_session_state():
    """Khởi tạo session state"""
    if 'api_key_manager' not in st.session_state:
        st.session_state.api_key_manager = APIKeyManager()
    
    if 'model_manager' not in st.session_state:
        st.session_state.model_manager = ModelManager(st.session_state.api_key_manager)
    
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = NumerologyChatbot(st.session_state.model_manager)
    
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    if 'user_info' not in st.session_state:
        st.session_state.user_info = None


def render_api_key_manager():
    """Render phần quản lý API keys"""
    st.header("🔑 Quản lý API Keys")
    
    # Tab cho từng provider
    tabs = st.tabs(["OpenAI", "Gemini", "Groq", "DeepSeek", "Tổng quan"])
    
    providers = ['openai', 'gemini', 'groq', 'deepseek']
    
    for i, provider in enumerate(providers):
        with tabs[i]:
            st.subheader(f"{provider.upper()} API Keys")
            
            # Hiển thị keys hiện có
            keys = st.session_state.api_key_manager.get_all_keys(provider)
            if keys:
                st.write("**Keys hiện có:**")
                for idx, masked_key in enumerate(keys):
                    col1, col2, col3 = st.columns([3, 1, 1])
                    with col1:
                        is_current = st.session_state.api_key_manager.keys[provider]['current_index'] == idx
                        prefix = "🟢 " if is_current else "⚪ "
                        st.text(f"{prefix}{masked_key}")
                    with col2:
                        if st.button("Chọn", key=f"select_{provider}_{idx}"):
                            st.session_state.api_key_manager.keys[provider]['current_index'] = idx
                            st.session_state.api_key_manager._save_keys()
                            st.success(f"Đã chọn key #{idx}")
                            st.rerun()
                    with col3:
                        if st.button("Xóa", key=f"delete_{provider}_{idx}"):
                            result = st.session_state.api_key_manager.remove_key(provider, idx)
                            st.info(result)
                            st.rerun()
            else:
                st.warning(f"Chưa có API key nào cho {provider}")
            
            # Form thêm key mới
            with st.form(f"add_key_{provider}"):
                new_key = st.text_input(
                    "Thêm API Key mới",
                    type="password",
                    key=f"new_key_{provider}"
                )
                submitted = st.form_submit_button("➕ Thêm Key")
                
                if submitted and new_key:
                    result = st.session_state.api_key_manager.add_key(provider, new_key)
                    st.success(result)
                    st.rerun()
            
            # Toggle enable/disable
            is_enabled = st.session_state.api_key_manager.keys[provider]['enabled']
            if st.checkbox(
                f"Bật {provider}",
                value=is_enabled,
                key=f"enable_{provider}"
            ):
                if not is_enabled:
                    st.session_state.api_key_manager.toggle_provider(provider)
                    st.rerun()
            else:
                if is_enabled:
                    st.session_state.api_key_manager.toggle_provider(provider)
                    st.rerun()
    
    # Tab tổng quan
    with tabs[-1]:
        st.subheader("📊 Tổng quan API Keys")
        status = st.session_state.api_key_manager.get_status()
        
        for provider, info in status.items():
            with st.expander(f"{provider.upper()}", expanded=False):
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Trạng thái", "🟢 Bật" if info['enabled'] else "🔴 Tắt")
                    st.metric("Số lượng keys", info['total_keys'])
                with col2:
                    st.metric("Key đang dùng", f"#{info['current_index']}")
                    if info['current_key']:
                        st.code(info['current_key'])


def render_model_manager():
    """Render phần quản lý models"""
    st.header("🤖 Quản lý Models")
    
    # Thông tin model hiện tại
    current_info = st.session_state.model_manager.get_current_info()
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Provider hiện tại", current_info['provider'] or "N/A")
    with col2:
        st.metric("Model", current_info['model'] or "N/A")
    with col3:
        st.metric("Temperature", current_info.get('temperature', 0.7))
    
    st.divider()
    
    # Chuyển đổi provider
    st.subheader("Chuyển đổi Model")
    
    available_providers = st.session_state.api_key_manager.get_available_providers()
    
    if not available_providers:
        st.error("Không có provider nào khả dụng! Vui lòng thêm API keys.")
        return
    
    selected_provider = st.selectbox(
        "Chọn Provider",
        available_providers,
        index=available_providers.index(current_info['provider']) 
              if current_info['provider'] in available_providers else 0
    )
    
    # Chọn model
    available_models = st.session_state.model_manager.get_available_models(selected_provider)
    
    current_model = st.session_state.model_manager.config['provider_settings'].get(
        selected_provider, {}
    ).get('model', available_models[0] if available_models else None)
    
    selected_model = st.selectbox(
        "Chọn Model",
        available_models,
        index=available_models.index(current_model) if current_model in available_models else 0
    )
    
    # Temperature
    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=2.0,
        value=current_info.get('temperature', 0.7),
        step=0.1
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔄 Áp dụng thay đổi", use_container_width=True):
            # Cập nhật settings
            st.session_state.model_manager.update_settings(
                selected_provider,
                {'model': selected_model, 'temperature': temperature}
            )
            
            # Switch provider
            result = st.session_state.model_manager.switch_provider(
                selected_provider,
                selected_model
            )
            st.success(result)
            st.rerun()
    
    with col2:
        if st.button("🔄 Rotate API Key", use_container_width=True):
            st.session_state.api_key_manager.rotate_key(selected_provider)
            st.session_state.model_manager.current_model = \
                st.session_state.model_manager._create_model(selected_provider)
            st.success(f"Đã rotate key cho {selected_provider}")
            st.rerun()
    
    # Auto-fallback setting
    st.divider()
    auto_fallback = st.session_state.model_manager.config.get('auto_fallback', True)
    if st.checkbox("Tự động chuyển provider khi lỗi", value=auto_fallback):
        st.session_state.model_manager.config['auto_fallback'] = True
        st.session_state.model_manager._save_config()
    else:
        st.session_state.model_manager.config['auto_fallback'] = False
        st.session_state.model_manager._save_config()


def render_chat_interface():
    """Render giao diện chat"""
    st.header("💬 Chat với Thần số học AI")
    
    # Hiển thị messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Hỏi về thần số học..."):
        # Kiểm tra user info
        if not st.session_state.user_info:
            st.warning("⚠️ Vui lòng nhập thông tin cá nhân ở sidebar trước!")
            return
        
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get bot response
        with st.chat_message("assistant"):
            with st.spinner("Đang suy nghĩ..."):
                try:
                    response = st.session_state.chatbot.chat(prompt)
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                except Exception as e:
                    error_msg = f"❌ Lỗi: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})


def render_user_info_sidebar():
    """Render sidebar thông tin người dùng"""
    st.sidebar.header("👤 Thông tin của bạn")
    
    with st.sidebar.form("user_info_form"):
        name = st.text_input("Họ và tên đầy đủ", placeholder="Nguyễn Văn A")
        nickname = st.text_input("Tên thường dùng/Biệt danh", placeholder="Bi, Bin, ...")
        gender = st.selectbox("Giới tính", ["Nam", "Nữ", "Khác"])
        birthdate = st.text_input("Ngày sinh (dd/mm/yyyy)", placeholder="01/01/1990")

        submitted = st.form_submit_button("🔮 Phân tích")

        if submitted:
            if name and birthdate:
                try:
                    user_info = st.session_state.chatbot.set_user_info(name, birthdate, nickname, gender)
                    st.session_state.user_info = user_info
                    st.success("✅ Đã lưu thông tin!")
                    # Hiển thị các chỉ số
                    st.json(user_info)
                except Exception as e:
                    st.error(f"❌ Lỗi: {str(e)}")
            else:
                st.warning("Vui lòng nhập đầy đủ thông tin!")
    
    # Nút xem phân tích tổng quan
    if st.session_state.user_info:
        if st.sidebar.button("📊 Xem phân tích tổng quan", use_container_width=True):
            with st.spinner("Đang tạo phân tích tổng quan..."):
                try:
                    analysis = st.session_state.chatbot.get_full_analysis()
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": analysis
                    })
                    st.rerun()
                except Exception as e:
                    st.sidebar.error(f"Lỗi: {str(e)}")
    
    # Clear chat button
    st.sidebar.divider()
    if st.sidebar.button("🗑️ Xóa lịch sử chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


def main():
    """Main app"""
    st.set_page_config(
        page_title="Thần Số Học AI",
        page_icon="🔮",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS
    st.markdown("""
        <style>
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
        }
        .stTabs [data-baseweb="tab"] {
            padding: 8px 16px;
        }
        </style>
    """, unsafe_allow_html=True)
    
    # Initialize
    init_session_state()
    
    # Title
    st.title("🔮 Chatbot Thần Số Học AI")
    st.caption("Hỗ trợ nhiều LLM: OpenAI, Gemini, Groq, DeepSeek")
    
    # Main tabs
    tab1, tab2, tab3 = st.tabs(["💬 Chat", "🔑 API Keys", "🤖 Models"])
    
    with tab1:
        # Sidebar for user info
        render_user_info_sidebar()
        
        # Chat interface
        render_chat_interface()
    
    with tab2:
        render_api_key_manager()
    
    with tab3:
        render_model_manager()


if __name__ == "__main__":
    main()