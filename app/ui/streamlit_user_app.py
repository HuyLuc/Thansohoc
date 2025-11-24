"""
Streamlit UI - Scientific Modern Design
Giao diện khoa học, hiện đại với Material Design 3 và color system chuyên nghiệp
"""
import streamlit as st
import os
import sys
from pathlib import Path
import base64
import mimetypes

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
    
    if 'wizard_step' not in st.session_state:
        st.session_state.wizard_step = 1
    
    if 'temp_inputs' not in st.session_state:
        st.session_state.temp_inputs = {
            'name': '',
            'nickname': '',
            'gender': '',
            'birthdate': ''
        }


def apply_scientific_css():
    """Scientific Modern CSS - Material Design 3 inspired"""
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
        
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        /* Premium gradient background - Blue/Teal (brighter + animated) */
        .stApp {
            background: linear-gradient(135deg, #0ea5e9 0%, #60a5fa 30%, #22d3ee 65%, #a7f3d0 100%);
            background-size: 180% 180%;
            animation: gradientShift 28s ease-in-out infinite alternate;
            min-height: 100vh;
            font-family: 'Inter', sans-serif;
            position: relative;
        }
        /* Numerology SVG pattern overlay */
        .stApp::before {
            content: '';
            position: fixed;
            inset: 0;
            pointer-events: none;
            background-image: url("data:image/svg+xml;utf8,\
<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300' viewBox='0 0 300 300'>\
  <defs>\
    <radialGradient id='g' cx='50%' cy='50%' r='50%'>\
      <stop offset='0%' stop-color='rgba(255,255,255,0.18)'/>\
      <stop offset='100%' stop-color='rgba(255,255,255,0)'/>\
    </radialGradient>\
  </defs>\
  <!-- sacred circles -->\
  <circle cx='150' cy='150' r='110' fill='none' stroke='rgba(255,255,255,0.08)' stroke-width='1'/>\
  <circle cx='150' cy='150' r='70'  fill='none' stroke='rgba(255,255,255,0.08)' stroke-width='1'/>\
  <circle cx='150' cy='150' r='40'  fill='none' stroke='rgba(255,255,255,0.08)' stroke-width='1'/>\
  <!-- triangle -->\
  <path d='M150 40 L245 230 L55 230 Z' fill='none' stroke='rgba(255,255,255,0.06)' stroke-width='1'/>\
  <!-- soft stars -->\
  <circle cx='40'  cy='60'  r='2' fill='url(%23g)'/>\
  <circle cx='260' cy='100' r='2' fill='url(%23g)'/>\
  <circle cx='80'  cy='240' r='2' fill='url(%23g)'/>\
  <circle cx='220' cy='250' r='2' fill='url(%23g)'/>\
  <!-- digits -->\
  <text x='20'  y='160' fill='rgba(255,255,255,0.07)' font-size='20' font-family='Inter, Arial'>1 2 3 4 5 6 7 8 9</text>\
  <text x='130' y='280' fill='rgba(255,255,255,0.06)' font-size='18' font-family='Inter, Arial'>3 6 9</text>\
  <text x='190' y='40'  fill='rgba(255,255,255,0.06)' font-size='18' font-family='Inter, Arial'>7 5 2</text>\
  </svg>");
            background-size: 520px 520px;
            background-repeat: repeat;
            opacity: .5;
            animation: patternDrift 60s linear infinite;
        }
        /* Subtle grain overlay */
        .stApp::after {
            content: '';
            position: fixed;
            inset: 0;
            pointer-events: none;
            background-image: radial-gradient(rgba(255,255,255,0.03) 1px, transparent 1px);
            background-size: 3px 3px;
            opacity: .25;
        }
        /* Aurora glow layer */
        .aurora { position: fixed; inset: -20vh -10vw -20vh -10vw; pointer-events:none; filter: blur(60px); opacity:.28; z-index:1; }
        .aurora::before, .aurora::after {
            content:''; position:absolute; width:60vw; height:60vh; border-radius:40%;
            background: radial-gradient(circle at 30% 30%, rgba(96,165,250,.9), rgba(34,211,238,.2) 60%, transparent 70%);
            animation: auroraDrift 48s ease-in-out infinite;
        }
        .aurora::after { left:40%; top:20%; background: radial-gradient(circle at 70% 50%, rgba(14,165,233,.9), rgba(20,184,166,.25) 60%, transparent 70%); animation-duration: 62s; animation-direction: alternate; }

        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        @keyframes patternDrift {
            from { background-position: 0 0; }
            to   { background-position: 520px 520px; }
        }
        @keyframes auroraDrift {
            0% { transform: translate(-10%, -10%) scale(1); }
            50% { transform: translate(10%, 5%) scale(1.15); }
            100% { transform: translate(-10%, -10%) scale(1); }
        }
        
        /* CSS-only Matrix Rain (numerology) */
        .matrix-rain { position: fixed; inset: 0; pointer-events: none; z-index: 0; }
        .matrix-rain span { position:absolute; top:-20vh; white-space: pre; color: rgba(246,231,178,.7); font-weight:700; letter-spacing: 1px; text-shadow: 0 0 8px rgba(241,196,15,.5), 0 0 14px rgba(20,184,166,.3); }
        .matrix-rain span::after { content: attr(data-d); writing-mode: vertical-rl; text-orientation: mixed; }
        @keyframes rain { from { transform: translate3d(0, -20vh, 0); opacity:.0 } 10%{opacity:.9} to { transform: translate3d(0, 120vh, 0); opacity:0 } }
        /* Constellation network (new motion style) */
        .constellation { position: fixed; inset: 0; pointer-events: none; z-index: 1; }
        .constellation .stars { position:absolute; inset:0; 
            background-image:
                radial-gradient(circle at 20px 30px, rgba(255,255,255,.14) 1px, transparent 1px),
                radial-gradient(circle at 60px 80px, rgba(241,196,15,.18) 1.2px, transparent 1.2px),
                radial-gradient(circle at 90px 50px, rgba(20,184,166,.18) 1px, transparent 1px);
            background-size: 120px 120px, 180px 180px, 150px 150px;
            animation: starsDrift 40s linear infinite;
            mix-blend-mode: screen;
        }
        .constellation .lines { position:absolute; inset:0;
            background-image: 
                repeating-linear-gradient(60deg, rgba(241,196,15,.12) 0 1px, transparent 1px 140px),
                repeating-linear-gradient(-60deg, rgba(20,184,166,.10) 0 1px, transparent 1px 160px);
            animation: linesDrift 60s linear infinite;
            opacity: .6;
            mix-blend-mode: screen;
        }
        @keyframes starsDrift { from { background-position: 0 0, 0 0, 0 0; } to { background-position: 400px 300px, -300px 200px, 250px -220px; } }
        @keyframes linesDrift { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }

        /* Soft gold/teal ribbons */
        .ribbons { position: fixed; inset: -10vh -10vw; pointer-events:none; z-index: 1; filter: blur(24px); opacity:.5; }
        .ribbons::before, .ribbons::after { content:''; position:absolute; inset:0; border-radius: 40%; }
        .ribbons::before { background: conic-gradient(from 200deg at 40% 40%, rgba(20,184,166,.35), transparent 40%, rgba(14,165,233,.35), transparent 70%, rgba(241,196,15,.35)); animation: ribbonSpin 38s linear infinite; }
        .ribbons::after  { background: conic-gradient(from 40deg at 60% 60%, rgba(241,196,15,.35), transparent 30%, rgba(14,165,233,.35), transparent 65%, rgba(20,184,166,.35)); animation: ribbonSpin 56s linear infinite reverse; }
        @keyframes ribbonSpin { from { transform: rotate(0deg) scale(1.1); } to { transform: rotate(360deg) scale(1.1); } }

        /* Meteors */
        .meteors { position: fixed; inset: 0; pointer-events: none; z-index: 2; }
        .meteors span { position:absolute; width:2px; height:2px; background: rgba(255,255,255,.9); box-shadow: 0 0 8px rgba(241,196,15,.6); border-radius:50%; filter: blur(.2px); animation: meteor 4.5s linear infinite; }
        @keyframes meteor { from { transform: translate(-10vw, -10vh); opacity:0 } 10% { opacity:1 } to { transform: translate(110vw, 110vh); opacity:0 } }
        
        /* Main container */
        .main .block-container {
            padding: 2.5rem 1.25rem;
            max-width: 1280px;
            position: relative;
            z-index: 2; /* above animated background */
            padding-bottom: 18rem; /* chừa khoảng trống cho chat input */
        }
        @media (min-width: 992px) {
            .main .block-container { padding: 3rem 2rem; }
        }
        
        /* Scientific wizard steps */
        .wizard-container {
            display: flex;
            justify-content: center;
            margin: 2rem 0 2.5rem 0;
        }
        
        .wizard-steps {
            display: flex;
            gap: 1.5rem;
            align-items: center;
        }
        
        .wizard-step {
            width: 60px;
            height: 60px;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.1);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            font-weight: 700;
            color: rgba(255, 255, 255, 0.6);
            border: 2px solid rgba(255, 255, 255, 0.2);
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
        }
        
        .wizard-step.active {
            background: linear-gradient(135deg, #2563eb, #1e40af);
            color: white;
            border-color: #2563eb;
            transform: scale(1.1);
            box-shadow: 0 8px 32px rgba(37, 99, 235, 0.45);
        }
        
        .wizard-step.completed {
            background: linear-gradient(135deg, #14b8a6, #0d9488);
            color: white;
            border-color: #14b8a6;
        }
        
        .wizard-step::after {
            content: '';
            position: absolute;
            top: 50%;
            left: 100%;
            width: 2rem;
            height: 3px;
            background: linear-gradient(90deg, rgba(255,255,255,0.25), rgba(37,99,235,0.5));
            transform: translateY(-50%);
        }
        
        .wizard-step:last-child::after {
            display: none;
        }
        
        /* Scientific inputs - Improved Contrast */
        .stTextInput>div>div>input {
            border-radius: 12px !important;
            border: 2px solid rgba(255, 255, 255, 0.35) !important;
            padding: 1rem 1.5rem !important;
            background: rgba(255, 255, 255, 0.85) !important;
            color: #1e293b !important;
            font-size: 1.05rem !important;
            font-weight: 600 !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
            backdrop-filter: blur(10px);
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1) !important;
        }
        .stTextInput>div>div>input:hover {
            border-color: rgba(37, 99, 235, 0.5) !important;
            background: rgba(255, 255, 255, 0.95) !important;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15) !important;
        }
        
        .stTextInput>div>div>input:focus {
            border-color: #2563eb !important;
            background: #ffffff !important;
            box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.25), 0 4px 16px rgba(0, 0, 0, 0.2) !important;
            outline: none !important;
        }
        
        .stTextInput>div>div>input::placeholder {
            color: rgba(30, 41, 59, 0.5) !important;
            font-weight: 500 !important;
        }
        
        /* Scientific labels - Enhanced */
        label p {
            font-weight: 700 !important;
            color: #ffffff !important;
            margin-bottom: 0.8rem !important;
            font-size: 1rem !important;
            text-transform: uppercase;
            letter-spacing: 0.8px;
            text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3) !important;
        }
        
        /* Selectbox - Improved Contrast */
        .stSelectbox>div>div>div {
            border-radius: 12px !important;
            border: 2px solid rgba(255, 255, 255, 0.35) !important;
            background: rgba(255, 255, 255, 0.85) !important;
            color: #1e293b !important;
            font-weight: 600 !important;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1) !important;
        }
        .stSelectbox>div>div>div:hover {
            border-color: rgba(37, 99, 235, 0.5) !important;
            background: rgba(255, 255, 255, 0.95) !important;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15) !important;
        }
        .stSelectbox>div>div>div>div {
            color: #1e293b !important;
            font-weight: 600 !important;
        }
        
        /* Date Input - Improved Contrast */
        .stDateInput>div>div>input {
            border-radius: 12px !important;
            border: 2px solid rgba(255, 255, 255, 0.35) !important;
            background: rgba(255, 255, 255, 0.85) !important;
            color: #1e293b !important;
            font-weight: 600 !important;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1) !important;
            padding: 1rem 1.5rem !important;
        }
        .stDateInput>div>div>input:hover {
            border-color: rgba(37, 99, 235, 0.5) !important;
            background: rgba(255, 255, 255, 0.95) !important;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15) !important;
        }
        .stDateInput>div>div>input:focus {
            border-color: #2563eb !important;
            background: #ffffff !important;
            box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.25), 0 4px 16px rgba(0, 0, 0, 0.2) !important;
        }
        
        /* Premium buttons (Blue) */
        .stButton>button {
            border-radius: 12px !important;
            background: linear-gradient(135deg, #2563eb, #1e40af) !important;
            color: white !important;
            border: none !important;
            padding: 1rem 2rem !important;
            font-weight: 600 !important;
            font-size: 1rem !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
            box-shadow: 0 4px 16px rgba(37, 99, 235, 0.35) !important;
            cursor: pointer;
            text-transform: none !important;
        }
        
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 24px rgba(37, 99, 235, 0.5) !important;
            background: linear-gradient(135deg, #1d4ed8, #1e3a8a) !important;
        }
        
        .stButton>button:active {
            transform: translateY(0) scale(0.98);
        }
        .stButton>button:disabled {
            filter: grayscale(.2);
            opacity: .7 !important;
            box-shadow: none !important;
        }
        
        /* Secondary buttons */
        .stButton>button[type="secondary"] {
            background: rgba(255, 255, 255, 0.1) !important;
            color: white !important;
            border: 2px solid rgba(255, 255, 255, 0.2) !important;
            box-shadow: none !important;
        }
        
        .stButton>button[type="secondary"]:hover {
            background: rgba(255, 255, 255, 0.2) !important;
            border-color: rgba(255, 255, 255, 0.4) !important;
        }
        
        /* Scientific number cards */
        .number-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(20px);
            border-radius: 16px;
            padding: 2rem 1.5rem;
            margin: 1rem;
            border: 1px solid rgba(255, 255, 255, 0.1);
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            text-align: center;
            min-height: 180px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            position: relative;
            overflow: hidden;
            z-index: 5;
        }
        
        .number-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 3px;
            background: linear-gradient(90deg, #2563eb, #14b8a6, #06b6d4, #60a5fa);
        }
        
        .number-card:hover {
            transform: translateY(-8px);
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
            border-color: rgba(59, 130, 246, 0.3);
            background: rgba(255, 255, 255, 0.08);
        }
        
        .big-number {
            font-size: 3.5rem !important;
            font-weight: 800 !important;
            background: linear-gradient(135deg, #60a5fa, #22d3ee, #14b8a6);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0;
            line-height: 1;
        }
        
        .number-label {
            color: #ffffff !important;
            font-size: 1.1rem;
            font-weight: 700 !important;
            margin-top: 1rem;
            text-transform: uppercase;
            letter-spacing: 0.8px;
            text-shadow: 0 2px 6px rgba(0, 0, 0, 0.5) !important;
        }
        
        .number-desc {
            color: #ffffff !important;
            font-size: 0.95rem;
            font-weight: 500 !important;
            margin-top: 0.5rem;
            line-height: 1.6;
            text-shadow: 0 1px 4px rgba(0, 0, 0, 0.5) !important;
        }
        
        /* Scientific chat - Enhanced Contrast */
        .stChatMessage {
            padding: 1.5rem !important;
            border-radius: 16px !important;
            margin: 1.5rem 0 !important;
            backdrop-filter: blur(10px);
            border: 2px solid rgba(255, 255, 255, 0.2);
        }
        
        .stChatMessage[data-testid="user"] {
            background: rgba(37, 99, 235, 0.25) !important;
            margin-left: 20%;
            border-color: rgba(96, 165, 250, 0.5);
            z-index: 5 !important;
        }
        
        .stChatMessage[data-testid="user"] p,
        .stChatMessage[data-testid="user"] div {
            color: #ffffff !important;
            font-weight: 500 !important;
        }
        
        .stChatMessage[data-testid="assistant"] {
            background: rgba(255, 255, 255, 0.95) !important;
            margin-right: 20%;
            border-color: rgba(20, 184, 166, 0.5);
            z-index: 5 !important;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.1) !important;
        }

        .stChatMessage:last-of-type {
            margin-bottom: 5rem !important;
        }
        
        .stChatMessage[data-testid="assistant"] p,
        .stChatMessage[data-testid="assistant"] div,
        .stChatMessage[data-testid="assistant"] span,
        .stChatMessage[data-testid="assistant"] li {
            color: #1e293b !important;
            font-weight: 500 !important;
        }
        
        .stChatMessage[data-testid="assistant"] h1,
        .stChatMessage[data-testid="assistant"] h2,
        .stChatMessage[data-testid="assistant"] h3,
        .stChatMessage[data-testid="assistant"] h4,
        .stChatMessage[data-testid="assistant"] strong {
            color: #0f172a !important;
            font-weight: 700 !important;
        }

        /* Sticky chat input */
        div[data-testid="stChatInput"] {
            position: sticky;
            bottom: 1.5rem;
            z-index: 50;
            max-width: 860px;
            margin: 0 auto;
            background: linear-gradient(145deg, rgba(9,14,34,0.95), rgba(13,20,45,0.9));
            border-radius: 38px;
            padding: 1.2rem 1.75rem !important;
            border: 1px solid rgba(148, 163, 184, 0.2);
            box-shadow: 0 35px 80px rgba(6, 12, 30, 0.6), inset 0 0 0 1px rgba(255,255,255,0.05);
            backdrop-filter: blur(22px);
        }

        div[data-testid="stChatInput"] textarea {
            background: rgba(248, 250, 252, 0.98);
            color: #0f172a;
            font-weight: 600;
            border-radius: 26px;
            border: 2px solid rgba(148,163,184,0.35);
            padding: 1.1rem 1.35rem;
            font-size: 1.05rem;
            box-shadow: inset 0 4px 10px rgba(15,23,42,0.18);
        }

        div[data-testid="stChatInput"] button {
            border-radius: 999px;
            padding: 0.85rem 1.9rem;
            background: linear-gradient(120deg, #34d399, #22d3ee, #3b82f6);
            color: white;
            border: none;
            font-weight: 700;
            letter-spacing: 0.4px;
            text-transform: uppercase;
            box-shadow: 0 20px 40px rgba(34,211,238,0.55);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }

        div[data-testid="stChatInput"] button span {
            font-size: 0.95rem;
        }

        div[data-testid="stChatInput"] button:hover {
            transform: translateY(-2px) scale(1.015);
            box-shadow: 0 24px 48px rgba(59,130,246,0.6);
        }
        
        /* Scientific alerts */
        .stAlert {
            border-radius: 12px;
            border-left: 4px solid;
            padding: 1.2rem;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .stSuccess {
            background: rgba(20, 184, 166, 0.15);
            border-left-color: #14b8a6;
            color: #99f6e4;
        }
        
        .stInfo {
            background: rgba(37, 99, 235, 0.15);
            border-left-color: #2563eb;
            color: #bfdbfe;
        }
        
        .stWarning {
            background: rgba(245, 158, 11, 0.15);
            border-left-color: #f59e0b;
            color: #fde68a;
        }
        
        .stError {
            background: rgba(239, 68, 68, 0.15);
            border-left-color: #ef4444;
            color: #fecaca;
        }
        
        /* Premium sidebar - Enhanced */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, 
                rgba(15, 23, 42, 0.95) 0%, 
                rgba(30, 41, 59, 0.95) 100%) !important;
            backdrop-filter: blur(20px) !important;
            border-right: 2px solid rgba(96, 165, 250, 0.3) !important;
            box-shadow: 4px 0 24px rgba(0, 0, 0, 0.3) !important;
        }
        
        section[data-testid="stSidebar"] > div {
            background: transparent !important;
        }
        
        /* Sidebar buttons */
        section[data-testid="stSidebar"] .stButton>button {
            width: 100% !important;
            background: linear-gradient(135deg, #1e40af, #1e3a8a) !important;
            border: 2px solid rgba(96, 165, 250, 0.4) !important;
            margin: 0.5rem 0 !important;
        }
        
        section[data-testid="stSidebar"] .stButton>button:hover {
            background: linear-gradient(135deg, #2563eb, #1e40af) !important;
            border-color: rgba(96, 165, 250, 0.6) !important;
            transform: translateX(4px);
        }
        
        /* Sidebar text */
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] label {
            color: rgba(255, 255, 255, 0.95) !important;
        }
        
        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3 {
            color: #ffffff !important;
        }
        
        /* Scientific titles */
        h1 {
            font-size: 2.5rem !important;
            font-weight: 800 !important;
            color: white !important;
            text-align: center;
            margin-bottom: 1rem !important;
            background: linear-gradient(135deg, #60a5fa, #22d3ee, #14b8a6);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        
        h2 {
            font-size: 1.8rem !important;
            color: #ffffff !important;
            text-align: center;
            font-weight: 700 !important;
            text-shadow: 0 2px 8px rgba(0, 0, 0, 0.5), 0 4px 16px rgba(0, 0, 0, 0.3) !important;
        }
        
        h3 {
            font-size: 1.4rem !important;
            color: #ffffff !important;
            font-weight: 700 !important;
            text-shadow: 0 2px 6px rgba(0, 0, 0, 0.4), 0 3px 12px rgba(0, 0, 0, 0.25) !important;
        }
        
        h4 {
            color: #ffffff !important;
            font-weight: 600 !important;
            text-shadow: 0 1px 4px rgba(0, 0, 0, 0.4) !important;
        }
        
        p {
            font-size: 1.05rem !important;
            line-height: 1.7 !important;
            color: #ffffff !important;
            font-weight: 500 !important;
            text-shadow: 0 1px 4px rgba(0, 0, 0, 0.5), 0 2px 8px rgba(0, 0, 0, 0.3) !important;
        }
        
        strong, b {
            color: #ffffff !important;
            font-weight: 700 !important;
            text-shadow: 0 1px 4px rgba(0, 0, 0, 0.6) !important;
        }
        
        ul, ol, li {
            color: #ffffff !important;
            text-shadow: 0 1px 4px rgba(0, 0, 0, 0.5) !important;
        }
        
        /* Scientific progress bar */
        .progress-container {
            width: 100%;
            height: 4px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 2px;
            overflow: hidden;
            margin: 2rem 0;
        }
        
        .progress-bar {
            height: 100%;
            background: linear-gradient(90deg, #2563eb, #22d3ee, #14b8a6);
            border-radius: 2px;
            transition: width 0.3s ease;
        }
        
        /* Scientific glass effect */
        .glass-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(20px);
            border-radius: 16px;
            padding: 2rem;
            margin: 2rem 0;
            border: 1px solid rgba(255, 255, 255, 0.1);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        }
        
        /* Scientific animations */
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .fade-in-up {
            animation: fadeInUp 0.6s ease-out;
        }
        
        /* Scientific scrollbar */
        ::-webkit-scrollbar {
            width: 8px;
        }
        
        ::-webkit-scrollbar-track {
            background: rgba(255, 255, 255, 0.1);
        }
        
        ::-webkit-scrollbar-thumb {
            background: rgba(37, 99, 235, 0.6);
            border-radius: 4px;
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: rgba(37, 99, 235, 0.8);
        }
    </style>
    """, unsafe_allow_html=True)

    # Override background with local asset if exists
    def _data_uri(p: Path) -> str:
        try:
            if p.exists():
                mime, _ = mimetypes.guess_type(str(p))
                mime = mime or 'image/jpeg'
                with open(p, 'rb') as f:
                    b64 = base64.b64encode(f.read()).decode('utf-8')
                return f"data:{mime};base64,{b64}"
        except Exception:
            pass
        return ""

    assets_bg = Path(__file__).parent / 'assets' / 'background.jpg'
    bg_url = os.environ.get('BACKGROUND_IMAGE_URL', '')
    if not bg_url:
        bg_url = _data_uri(assets_bg)
    if not bg_url:
        bg_url = (
            "https://images.unsplash.com/photo-1444703686981-a3abbc4d4fe3?auto=format&fit=crop&w=1920&q=80"
        )

    st.markdown(f"""
    <style>
        .stApp {{
            background: linear-gradient(120deg, rgba(6,12,28,0.72), rgba(8,16,36,0.58) 50%, rgba(10,22,46,0.72)), url('{bg_url}') !important;
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }}
    </style>
    """, unsafe_allow_html=True)


def render_wizard_steps():
    """Render scientific wizard step indicators"""
    steps = [
        ("1", "Name"),
        ("2", "Gender"),
        ("3", "Birth"),
        ("4", "Ready")
    ]
    
    progress = (st.session_state.wizard_step - 1) / 3 * 100
    
    html = f'''
    <div class="wizard-container">
        <div class="wizard-steps">
    '''
    for i, (num, label) in enumerate(steps):
        step_class = "active" if st.session_state.wizard_step == i+1 else (
            "completed" if i+1 < st.session_state.wizard_step else ""
        )
        html += f'<div class="wizard-step {step_class}">{num}</div>'
    
    html += '''
        </div>
    </div>
    <div class="progress-container">
        <div class="progress-bar" style="width: ''' + str(progress) + '''%"></div>
    </div>
    '''
    st.markdown(html, unsafe_allow_html=True)


def render_step_1():
    """Step 1: Name Input - Scientific Design"""
    st.markdown("""
    <div class="glass-card fade-in-up">
        <h1>✨ Nhập Thông Tin Cá Nhân</h1>
        <p style='text-align: center; margin-bottom: 2rem;'>
            Bước 1/4: Hãy cung cấp tên của bạn để bắt đầu phân tích
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        name = st.text_input(
            "👤 Họ và tên đầy đủ",
            value=st.session_state.temp_inputs['name'],
            placeholder="Ví dụ: Nguyễn Văn An",
            key="name_input"
        )
        
        nickname = st.text_input(
            "🏷️ Tên thường dùng (tùy chọn)",
            value=st.session_state.temp_inputs['nickname'],
            placeholder="Ví dụ: An, Anh...",
            key="nickname_input"
        )
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Tiếp theo →", use_container_width=True, type="primary"):
                if name:
                    st.session_state.temp_inputs['name'] = name
                    st.session_state.temp_inputs['nickname'] = nickname
                    st.session_state.wizard_step = 2
                    st.rerun()
                else:
                    st.warning("⚠️ Vui lòng nhập tên!")


def render_step_2():
    """Step 2: Gender Selection - Scientific Design"""
    st.markdown("""
    <div class="glass-card fade-in-up">
        <h1>⚧️ Giới Tính</h1>
        <p style='text-align: center; margin-bottom: 2rem;'>
            Bước 2/4: Chọn giới tính để phân tích chính xác hơn
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    genders = [
        ("Nam", "🚹"),
        ("Nữ", "🚺"),
        ("Khác", "⚧️")
    ]
    
    cols = st.columns(3)
    for i, (gender, emoji) in enumerate(genders):
        with cols[i]:
            selected = st.session_state.temp_inputs['gender'] == gender
            if st.button(
                f"{emoji}\n\n{gender}",
                key=f"gender_{i}",
                use_container_width=True,
                type="primary" if selected else "secondary"
            ):
                st.session_state.temp_inputs['gender'] = gender
                st.session_state.wizard_step = 3
                st.rerun()
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.session_state.temp_inputs['gender']:
            if st.button("Tiếp theo →", use_container_width=True, type="primary"):
                st.session_state.wizard_step = 3
                st.rerun()


def render_step_3():
    """Step 3: Birthday Input - Scientific Design"""
    st.markdown("""
    <div class="glass-card fade-in-up">
        <h1>📅 Ngày Sinh</h1>
        <p style='text-align: center; margin-bottom: 2rem;'>
            Bước 3/4: Nhập ngày sinh để tính toán các chỉ số thần số học
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        birthdate = st.text_input(
            "📅 Ngày sinh (dd/mm/yyyy)",
            value=st.session_state.temp_inputs['birthdate'],
            placeholder="01/01/1990",
            key="birthdate_input"
        )
        
        st.info("💡 Ví dụ: 15/08/1990, 01/01/2000")
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Hoàn tất ✅", use_container_width=True, type="primary"):
                if birthdate:
                    st.session_state.temp_inputs['birthdate'] = birthdate
                    st.session_state.wizard_step = 4
                    st.rerun()
                else:
                    st.warning("⚠️ Vui lòng nhập ngày sinh!")


def render_step_4():
    """Step 4: Display Results - Scientific Design"""
    st.markdown("""
    <div class="glass-card fade-in-up">
        <h1>🔮 Phân Tích Hoàn Tất</h1>
        <p style='text-align: center; margin-bottom: 2rem;'>
            Bước 4/4: Kết quả phân tích thần số học của bạn
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    try:
        user_info = st.session_state.chatbot.set_user_info(
            st.session_state.temp_inputs['name'],
            st.session_state.temp_inputs['birthdate'],
            st.session_state.temp_inputs['nickname'],
            st.session_state.temp_inputs['gender']
        )
        st.session_state.user_info = user_info
        st.session_state.messages = []
        
        st.success("✅ Phân tích thành công!")
        
        st.markdown("### 📊 Các Chỉ Số Thần Số Học")
        
        col1, col2, col3, col4 = st.columns(4)
        
        numbers = [
            (user_info.get('life_path', '-'), '🛤️', 'Đường Đời', 'Con đường cuộc sống tổng thể'),
            (user_info.get('expression', '-'), '💬', 'Biểu Đạt', 'Tài năng và khả năng bẩm sinh'),
            (user_info.get('soul_urge', '-'), '🫀', 'Linh Hồn', 'Khát vọng và mong muốn sâu thẳm'),
            (user_info.get('birthday', '-'), '📅', 'Ngày Sinh', 'Đặc điểm cá nhân và tính cách')
        ]
        
        columns = [col1, col2, col3, col4]
        for i, (num, emoji, label, desc) in enumerate(numbers):
            with columns[i]:
                st.markdown(f"""
                <div class="number-card fade-in-up">
                    <div class="big-number">{num}</div>
                    <div class="number-label">{emoji} {label}</div>
                    <div class="number-desc">{desc}</div>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        if st.button("Bắt đầu trò chuyện 💬", use_container_width=True, type="primary"):
            st.session_state.wizard_step = 1
            st.rerun()
            
    except Exception as e:
        st.error(f"❌ Lỗi: {str(e)}")
        if st.button("Quay lại", use_container_width=True):
            st.session_state.wizard_step = 1
            st.rerun()


def render_chat_interface():
    """Scientific chat interface"""
    st.markdown("### 💬 Trò Chuyện Với AI")
    
    if not st.session_state.messages:
        st.info("👋 Hãy hỏi tôi bất cứ điều gì về thần số học!")
    
    st.markdown("#### 💡 Câu Hỏi Gợi Ý")
    cols = st.columns(4)
    questions = [
        "Tính cách của tôi?",
        "Điểm mạnh là gì?",
        "Nghề nghiệp phù hợp?",
        "Tình yêu & Hôn nhân?"
    ]
    
    for i, col in enumerate(cols):
        if col.button(f"💭 {questions[i]}", key=f"q_{i}", use_container_width=True):
            st.session_state.messages.append({"role": "user", "content": questions[i]})
            with st.spinner("🔮 Đang phân tích..."):
                try:
                    response = st.session_state.chatbot.chat(questions[i])
                    st.session_state.messages.append({"role": "assistant", "content": response})
                except Exception as e:
                    st.session_state.messages.append({"role": "assistant", "content": f"Lỗi: {str(e)}"})
            st.rerun()
    
    st.markdown("---")
    
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    if prompt := st.chat_input("💭 Hỏi về thần số học...", disabled=not st.session_state.user_info):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        with st.chat_message("assistant"):
            with st.spinner("🔮 Đang suy nghĩ..."):
                try:
                    response = st.session_state.chatbot.chat(prompt)
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                except Exception as e:
                    error_msg = f"❌ Lỗi: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})


def render_sidebar():
    """Scientific sidebar controls"""
    with st.sidebar:
        st.markdown("""
        <div style='text-align: center; padding: 2rem 0;'>
            <h2 style='color: white; font-weight: 700; font-size: 1.5rem;'>
                ⚙️ ĐIỀU KHIỂN
            </h2>
            <p style='color: rgba(255, 255, 255, 0.6); font-size: 0.9rem; margin-top: 0.5rem;'>
                Quản lý phiên làm việc
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🔄 Nhập thông tin mới", use_container_width=True, type="primary"):
            st.session_state.user_info = None
            st.session_state.wizard_step = 1
            st.session_state.messages = []
            st.rerun()
        
        if st.button("🗑️ Xóa chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
        
        st.markdown("---")
        
        # Model info
        current_info = st.session_state.model_manager.get_current_info()
        st.markdown("""
        <div style='background: rgba(59, 130, 246, 0.1); padding: 1rem; border-radius: 8px; margin: 1rem 0; border: 1px solid rgba(59, 130, 246, 0.2);'>
            <p style='color: #93c5fd; text-align: center; font-weight: 600; margin-bottom: 0.5rem;'>
                🤖 MODEL
            </p>
            <p style='color: white; text-align: center; font-size: 1.1rem; font-weight: 700; margin: 0;'>
                {provider}
            </p>
        </div>
        """.format(provider=current_info.get('provider', 'N/A').upper()), unsafe_allow_html=True)


def main():
    """Main app - Scientific Modern Design"""
    st.set_page_config(
        page_title="🔮 Thần Số Học AI - Scientific",
        page_icon="🔮",
        layout="centered",
        initial_sidebar_state="expanded"
    )
    
    apply_scientific_css()
    init_session_state()
    render_sidebar()
    # floating digits layer
    st.markdown("""
    <div class="aurora"></div>
    <div class="matrix-rain">
        <span style="left:6%;  animation: rain 12s linear infinite 0s;"  data-d="1\n7\n4\n9\n2\n5\n8"></span>
        <span style="left:14%; animation: rain 14s linear infinite 1s;" data-d="3\n5\n7\n1\n9\n6\n2"></span>
        <span style="left:22%; animation: rain 10s linear infinite .6s;" data-d="8\n2\n6\n4\n3\n1\n7"></span>
        <span style="left:31%; animation: rain 13s linear infinite 2s;" data-d="4\n9\n2\n7\n5\n3\n6"></span>
        <span style="left:40%; animation: rain 11s linear infinite 1.2s;" data-d="7\n1\n3\n8\n6\n4\n9"></span>
        <span style="left:49%; animation: rain 15s linear infinite .3s;" data-d="2\n6\n5\n9\n1\n8\n3"></span>
        <span style="left:58%; animation: rain 12s linear infinite 1.6s;" data-d="9\n3\n8\n5\n2\n7\n4"></span>
        <span style="left:67%; animation: rain 13s linear infinite .9s;" data-d="5\n8\n1\n6\n4\n2\n7"></span>
        <span style="left:76%; animation: rain 10s linear infinite 2.4s;" data-d="6\n4\n9\n2\n7\n5\n1"></span>
        <span style="left:85%; animation: rain 16s linear infinite .5s;" data-d="3\n7\n2\n1\n8\n6\n4"></span>
        <span style="left:93%; animation: rain 11s linear infinite 1.8s;" data-d="8\n5\n4\n3\n9\n1\n2"></span>
    </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.user_info:
        render_wizard_steps()
        
        if st.session_state.wizard_step == 1:
            render_step_1()
        elif st.session_state.wizard_step == 2:
            render_step_2()
        elif st.session_state.wizard_step == 3:
            render_step_3()
        elif st.session_state.wizard_step == 4:
            render_step_4()
    else:
        render_chat_interface()


if __name__ == "__main__":
    main()