"""
Streamlit UI - Beautiful Numerology Chatbot Interface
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


def apply_custom_css():
    """Apply beautiful custom CSS"""
    st.markdown("""
    <style>
        /* Main background with gradient */
        .main .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }
        
        /* Headers styling */
        h1 {
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-size: 3rem !important;
            font-weight: 800 !important;
            margin-bottom: 1rem;
        }
        
        h2 {
            color: #667eea !important;
            font-weight: 700 !important;
            border-bottom: 2px solid #667eea;
            padding-bottom: 0.5rem;
        }
        
        /* Card styling */
        .streamlit-expanderHeader {
            background-color: #f8f9fa;
            border-radius: 10px;
            padding: 1rem;
            margin: 0.5rem 0;
        }
        
        /* Chat messages styling */
        .stChatMessage {
            border-radius: 15px;
            padding: 1rem;
            margin: 1rem 0;
        }
        
        .stChatMessage[data-testid="user"] {
            background-color: #f0f2f6;
        }
        
        .stChatMessage[data-testid="assistant"] {
            background-color: #e6f0ff;
        }
        
        /* Sidebar styling */
        .css-1d391kg {
            background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
            padding-top: 2rem;
        }
        
        /* Button styling */
        .stButton>button {
            border-radius: 20px;
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 0.5rem 2rem;
            font-weight: 600;
            transition: all 0.3s;
        }
        
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }
        
        /* Input fields */
        .stTextInput>div>div>input {
            border-radius: 10px;
            border: 2px solid #e0e0e0;
        }
        
        .stTextInput>div>div>input:focus {
            border-color: #667eea;
        }
        
        /* Tabs styling */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
        }
        
        .stTabs [data-baseweb="tab"] {
            border-radius: 10px 10px 0 0;
            padding: 10px 20px;
            font-weight: 600;
        }
        
        /* Success/info/warning messages */
        .stSuccess {
            border-radius: 10px;
            background-color: #d4edda;
            border-left: 4px solid #28a745;
        }
        
        .stInfo {
            border-radius: 10px;
            background-color: #d1ecf1;
            border-left: 4px solid #17a2b8;
        }
        
        .stWarning {
            border-radius: 10px;
            background-color: #fff3cd;
            border-left: 4px solid #ffc107;
        }
        
        /* Spinner animation */
        .stSpinner > div {
            border: 3px solid #667eea;
            border-radius: 50%;
            border-top: 3px solid transparent;
        }
        
        /* Metric cards */
        .stMetric {
            background-color: #f8f9fa;
            padding: 1rem;
            border-radius: 10px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        
        /* Footer */
        .reportview-container .main footer {
            background-color: transparent;
        }
    </style>
    """, unsafe_allow_html=True)


def render_user_info_sidebar():
    """Render sidebar thông tin người dùng - Beautiful version"""
    st.sidebar.markdown("## ✨ Thông tin của bạn")
    st.sidebar.markdown("---")
    
    with st.sidebar.form("user_info_form"):
        name = st.text_input("👤 Họ và tên đầy đủ", placeholder="Ví dụ: Nguyễn Văn A")
        nickname = st.text_input("🏷️ Tên thường dùng", placeholder="Ví dụ: Anh, Bin, ...")
        gender = st.selectbox("⚧️ Giới tính", ["Nam", "Nữ", "Khác"])
        birthdate = st.text_input("📅 Ngày sinh (dd/mm/yyyy)", placeholder="01/01/1990")
        
        submitted = st.form_submit_button("🔮 Phân tích Vận Mệnh", use_container_width=True)
        
        if submitted:
            if name and birthdate:
                try:
                    user_info = st.session_state.chatbot.set_user_info(name, birthdate, nickname, gender)
                    st.session_state.user_info = user_info
                    st.sidebar.success("✅ Đã lưu thông tin thành công!")
                    
                    # Hiển thị các chỉ số đẹp
                    with st.sidebar.expander("📊 Các chỉ số của bạn", expanded=True):
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("🛤️ Đường đời", user_info.get('life_path', 'N/A'))
                            st.metric("💬 Biểu đạt", user_info.get('expression', 'N/A'))
                        with col2:
                            st.metric("🫀 Linh hồn", user_info.get('soul_urge', 'N/A'))
                            st.metric("📅 Ngày sinh", user_info.get('birthday', 'N/A'))
                except Exception as e:
                    st.sidebar.error(f"❌ Lỗi: {str(e)}")
            else:
                st.sidebar.warning("⚠️ Vui lòng nhập đầy đủ họ tên và ngày sinh!")
    
    # Nút xem phân tích tổng quan
    if st.session_state.user_info:
        st.sidebar.markdown("---")
        if st.sidebar.button("📊 Phân tích tổng quan", use_container_width=True):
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
    st.sidebar.markdown("---")
    if st.sidebar.button("🗑️ Xóa lịch sử chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    
    # Model info
    if st.session_state.user_info:
        st.sidebar.markdown("---")
        current_info = st.session_state.model_manager.get_current_info()
        st.sidebar.caption(f"**Model hiện tại:** {current_info.get('provider', 'N/A')}")


def render_chat_interface():
    """Render giao diện chat - Beautiful version"""
    st.markdown("### 💬 Chat về Thần Số Học")
    st.caption("Hỏi bất cứ điều gì về vận mệnh, tính cách, và cuộc sống của bạn!")
    
    # Welcome message cho user mới
    if not st.session_state.messages and st.session_state.user_info:
        st.info("👋 Chào mừng! Tôi đã sẵn sàng trò chuyện về thần số học của bạn.")
    
    # Hiển thị messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("💭 Hỏi về thần số học...", disabled=not st.session_state.user_info):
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
            with st.spinner("🔮 Đang phân tích vận mệnh..."):
                try:
                    response = st.session_state.chatbot.chat(prompt)
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                except Exception as e:
                    error_msg = f"❌ Lỗi: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})


def render_api_key_manager():
    """Render phần quản lý API keys - Beautiful version"""
    st.markdown("## 🔑 Quản lý API Keys")
    st.caption("Thêm và quản lý API keys cho các providers khác nhau")
    
    # Tab cho từng provider với emoji
    tabs = st.tabs(["🤖 OpenAI", "🌟 Gemini", "⚡ Groq", "💡 DeepSeek", "📊 Tổng quan"])
    
    providers = ['openai', 'gemini', 'groq', 'deepseek']
    provider_names = ['OpenAI', 'Gemini', 'Groq', 'DeepSeek']
    
    for i, provider in enumerate(providers):
        with tabs[i]:
            st.subheader(f"{provider_names[i]} API Keys")
            
            # Status card
            is_enabled = st.session_state.api_key_manager.keys[provider]['enabled']
            status_color = "🟢" if is_enabled else "🔴"
            status_text = "Đang bật" if is_enabled else "Đang tắt"
            
            st.info(f"{status_color} **Trạng thái:** {status_text}")
            
            # Hiển thị keys hiện có
            keys = st.session_state.api_key_manager.get_all_keys(provider)
            if keys:
                st.write("**📝 Keys hiện có:**")
                for idx, masked_key in enumerate(keys):
                    col1, col2, col3 = st.columns([3, 1, 1])
                    with col1:
                        is_current = st.session_state.api_key_manager.keys[provider]['current_index'] == idx
                        prefix = "🟢 **Đang dùng**" if is_current else "⚪ Không dùng"
                        st.markdown(f"{prefix}")
                        st.code(masked_key)
                    with col2:
                        if st.button("✅", key=f"select_{provider}_{idx}", help="Chọn key này"):
                            st.session_state.api_key_manager.keys[provider]['current_index'] = idx
                            st.session_state.api_key_manager._save_keys()
                            st.success(f"Đã chọn key #{idx}")
                            st.rerun()
                    with col3:
                        if st.button("🗑️", key=f"delete_{provider}_{idx}", help="Xóa key này"):
                            result = st.session_state.api_key_manager.remove_key(provider, idx)
                            st.info(result)
                            st.rerun()
            else:
                st.warning(f"⚠️ Chưa có API key nào cho {provider_names[i]}")
            
            # Form thêm key mới
            with st.form(f"add_key_{provider}"):
                new_key = st.text_input(
                    f"➕ Thêm {provider_names[i]} API Key",
                    type="password",
                    key=f"new_key_{provider}",
                    placeholder="Nhập API key của bạn..."
                )
                submitted = st.form_submit_button(f"➕ Thêm {provider_names[i]} Key", use_container_width=True)
                
                if submitted and new_key:
                    result = st.session_state.api_key_manager.add_key(provider, new_key)
                    st.success(result)
                    st.rerun()
            
            # Toggle enable/disable
            st.divider()
            col1, col2 = st.columns([2, 1])
            with col1:
                toggle = st.checkbox(
                    f"Bật {provider_names[i]}",
                    value=is_enabled,
                    key=f"enable_{provider}"
                )
            with col2:
                if toggle != is_enabled:
                    st.session_state.api_key_manager.toggle_provider(provider)
                    st.rerun()
    
    # Tab tổng quan
    with tabs[-1]:
        st.markdown("### 📊 Tổng quan API Keys")
        st.caption("Xem trạng thái của tất cả providers")
        
        status = st.session_state.api_key_manager.get_status()
        
        for provider, info in status.items():
            with st.expander(f"{provider.upper()}", expanded=False):
                col1, col2 = st.columns(2)
                with col1:
                    status_icon = "🟢" if info['enabled'] else "🔴"
                    st.metric("Trạng thái", f"{status_icon} {'Bật' if info['enabled'] else 'Tắt'}")
                    st.metric("Số lượng keys", info['total_keys'])
                with col2:
                    st.metric("Key đang dùng", f"#{info['current_index']}")
                    if info['current_key']:
                        st.code(info['current_key'])


def render_model_manager():
    """Render phần quản lý models - Beautiful version"""
    st.markdown("## 🤖 Quản lý Models")
    st.caption("Chọn và cấu hình AI model để sử dụng")
    
    # Thông tin model hiện tại - Card đẹp
    current_info = st.session_state.model_manager.get_current_info()
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("🔄 Provider", current_info['provider'] or "N/A")
    with col2:
        st.metric("🤖 Model", current_info['model'] or "N/A")
    with col3:
        st.metric("🌡️ Temperature", current_info.get('temperature', 0.7))
    with col4:
        st.metric("📝 Max Tokens", current_info.get('max_tokens', 2000))
    
    st.divider()
    
    # Chuyển đổi provider
    st.markdown("### 🔄 Chuyển đổi Model")
    
    available_providers = st.session_state.api_key_manager.get_available_providers()
    
    if not available_providers:
        st.error("❌ Không có provider nào khả dụng! Vui lòng thêm API keys trong tab 🔑 API Keys.")
        st.info("💡 Bạn có thể lấy API keys miễn phí tại:")
        st.markdown("- **Gemini (FREE)**: https://makersuite.google.com/app/apikey")
        st.markdown("- **Groq (FREE)**: https://console.groq.com/keys")
        st.markdown("- **DeepSeek (FREE)**: https://platform.deepseek.com/api_keys")
        return
    
    selected_provider = st.selectbox(
        "🌟 Chọn Provider",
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
        "🤖 Chọn Model",
        available_models,
        index=available_models.index(current_model) if current_model in available_models else 0
    )
    
    # Temperature
    temperature = st.slider(
        "🌡️ Temperature (Độ sáng tạo)",
        min_value=0.0,
        max_value=2.0,
        value=current_info.get('temperature', 0.7),
        step=0.1,
        help="0.0 = chính xác nhất, 2.0 = sáng tạo nhất"
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("✨ Áp dụng thay đổi", use_container_width=True, type="primary"):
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
            st.success("✅ " + result)
            st.rerun()
    
    with col2:
        if st.button("🔄 Rotate API Key", use_container_width=True):
            st.session_state.api_key_manager.rotate_key(selected_provider)
            st.session_state.model_manager.current_model = \
                st.session_state.model_manager._create_model(selected_provider)
            st.success(f"✅ Đã rotate key cho {selected_provider}")
            st.rerun()
    
    # Auto-fallback setting
    st.divider()
    auto_fallback = st.session_state.model_manager.config.get('auto_fallback', True)
    new_fallback = st.checkbox(
        "🔄 Tự động chuyển provider khi lỗi",
        value=auto_fallback,
        help="Khi một provider gặp lỗi, tự động thử provider tiếp theo"
    )
    
    if new_fallback != auto_fallback:
        st.session_state.model_manager.config['auto_fallback'] = new_fallback
        st.session_state.model_manager._save_config()
        st.rerun()


def main():
    """Main app với giao diện đẹp"""
    st.set_page_config(
        page_title="🔮 Thần Số Học AI",
        page_icon="🔮",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Apply custom CSS
    apply_custom_css()
    
    # Initialize
    init_session_state()
    
    # Header đẹp
    st.markdown("""
    <div style='text-align: center; padding: 2rem 0;'>
        <h1>🔮 Thần Số Học AI</h1>
        <p style='font-size: 1.2rem; color: #667eea; margin-top: -1rem;'>
            Phân tích vận mệnh và tính cách qua con số
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Provider badges
    st.markdown("""
    <div style='text-align: center; margin-bottom: 2rem;'>
        <span style='background: linear-gradient(90deg, #667eea 0%, #764ba2 100%); 
                     color: white; padding: 0.5rem 1rem; border-radius: 20px; margin: 0 5px;'>
            🤖 Multi-LLM
        </span>
        <span style='background: linear-gradient(90deg, #f093fb 0%, #f5576c 100%); 
                     color: white; padding: 0.5rem 1rem; border-radius: 20px; margin: 0 5px;'>
            🔮 RAG Powered
        </span>
        <span style='background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%); 
                     color: white; padding: 0.5rem 1rem; border-radius: 20px; margin: 0 5px;'>
            ⚡ Smart Chat
        </span>
    </div>
    """, unsafe_allow_html=True)
    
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
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #888; padding: 1rem 0;'>
        <p>🔮 Made with ❤️ for Numerology Enthusiasts</p>
        <p style='font-size: 0.9rem;'>
            Hỗ trợ: OpenAI • Gemini • Groq • DeepSeek
        </p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
