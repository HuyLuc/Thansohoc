"""
Model Manager - Quản lý nhiều LLM providers
File: src/llm/model_manager.py
"""
import os
from typing import Optional, Dict, Any
from langchain.chat_models import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from langchain.schema import BaseMessage, HumanMessage, AIMessage
import yaml


class ModelManager:
    """Quản lý và chuyển đổi giữa các LLM models"""
    
    SUPPORTED_PROVIDERS = {
        'openai': {
            'models': ['gpt-3.5-turbo', 'gpt-4', 'gpt-4-turbo'],
            'class': ChatOpenAI,
            'default_model': 'gpt-3.5-turbo'
        },
        'gemini': {
            'models': ['gemini-pro', 'gemini-1.5-pro', 'gemini-1.5-flash'],
            'class': ChatGoogleGenerativeAI,
            'default_model': 'gemini-pro'
        },
        'groq': {
            'models': [
                'mixtral-8x7b-32768',
                'llama3-70b-8192',
                'llama3-8b-8192',
                'gemma-7b-it'
            ],
            'class': ChatGroq,
            'default_model': 'mixtral-8x7b-32768'
        },
        'deepseek': {
            'models': ['deepseek-chat', 'deepseek-coder'],
            'class': ChatOpenAI,  # DeepSeek tương thích OpenAI API
            'default_model': 'deepseek-chat',
            'base_url': 'https://api.deepseek.com'
        }
    }
    
    def __init__(self, api_key_manager, config_path: str = "configs/models.yaml"):
        self.api_key_manager = api_key_manager
        self.config_path = config_path
        self.config = self._load_config()
        self.current_provider = self.config.get('default_provider', 'openai')
        self.current_model = None
        self._initialize_model()
    
    def _load_config(self) -> Dict:
        """Load cấu hình models"""
        if not os.path.exists(self.config_path):
            self._create_default_config()
        
        with open(self.config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f) or {}
    
    def _create_default_config(self):
        """Tạo file config mặc định"""
        default_config = {
            'default_provider': 'gemini',  # Free tier tốt nhất
            'fallback_order': ['gemini', 'groq', 'deepseek', 'openai'],
            'auto_fallback': True,  # Tự động chuyển khi lỗi
            'temperature': 0.7,
            'max_tokens': 2000,
            'provider_settings': {
                'openai': {
                    'model': 'gpt-3.5-turbo',
                    'temperature': 0.7
                },
                'gemini': {
                    'model': 'gemini-pro',
                    'temperature': 0.7
                },
                'groq': {
                    'model': 'mixtral-8x7b-32768',
                    'temperature': 0.7
                },
                'deepseek': {
                    'model': 'deepseek-chat',
                    'temperature': 0.7
                }
            }
        }
        
        os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
        with open(self.config_path, 'w', encoding='utf-8') as f:
            yaml.dump(default_config, f, default_flow_style=False)
    
    def _initialize_model(self):
        """Khởi tạo model hiện tại"""
        try:
            self.current_model = self._create_model(self.current_provider)
        except Exception as e:
            print(f"⚠️ Không thể khởi tạo {self.current_provider}: {e}")
            self._fallback_to_next_provider()
    
    def _create_model(self, provider: str):
        """Tạo instance của model"""
        if provider not in self.SUPPORTED_PROVIDERS:
            raise ValueError(f"Provider không được hỗ trợ: {provider}")
        
        api_key = self.api_key_manager.get_key(provider)
        if not api_key:
            raise ValueError(f"Không có API key cho {provider}")
        
        provider_info = self.SUPPORTED_PROVIDERS[provider]
        provider_settings = self.config['provider_settings'].get(provider, {})
        
        model_name = provider_settings.get('model', provider_info['default_model'])
        temperature = provider_settings.get('temperature', self.config.get('temperature', 0.7))
        
        # Tạo model dựa trên provider
        if provider == 'openai':
            return ChatOpenAI(
                model=model_name,
                temperature=temperature,
                openai_api_key=api_key,
                max_tokens=self.config.get('max_tokens', 2000)
            )
        
        elif provider == 'gemini':
            return ChatGoogleGenerativeAI(
                model=model_name,
                google_api_key=api_key,
                temperature=temperature,
                convert_system_message_to_human=True
            )
        
        elif provider == 'groq':
            return ChatGroq(
                model=model_name,
                groq_api_key=api_key,
                temperature=temperature
            )
        
        elif provider == 'deepseek':
            return ChatOpenAI(
                model=model_name,
                openai_api_key=api_key,
                openai_api_base=provider_info['base_url'],
                temperature=temperature,
                max_tokens=self.config.get('max_tokens', 2000)
            )
        
        else:
            raise ValueError(f"Provider chưa được implement: {provider}")
    
    def switch_provider(self, provider: str, model: Optional[str] = None):
        """Chuyển sang provider khác"""
        if provider not in self.SUPPORTED_PROVIDERS:
            return f"❌ Provider không được hỗ trợ: {provider}"
        
        # Kiểm tra có API key không
        api_key = self.api_key_manager.get_key(provider)
        if not api_key:
            return f"❌ Không có API key cho {provider}"
        
        try:
            # Cập nhật model nếu được chỉ định
            if model:
                if model not in self.SUPPORTED_PROVIDERS[provider]['models']:
                    return f"❌ Model không hợp lệ cho {provider}"
                self.config['provider_settings'][provider]['model'] = model
                self._save_config()
            
            # Tạo model mới
            self.current_model = self._create_model(provider)
            self.current_provider = provider
            
            current_model = self.config['provider_settings'][provider]['model']
            return f"✅ Đã chuyển sang {provider} - {current_model}"
        
        except Exception as e:
            return f"❌ Lỗi khi chuyển provider: {str(e)}"
    
    def _fallback_to_next_provider(self):
        """Tự động chuyển sang provider tiếp theo"""
        if not self.config.get('auto_fallback', True):
            return
        
        fallback_order = self.config.get('fallback_order', [])
        current_index = fallback_order.index(self.current_provider) if self.current_provider in fallback_order else -1
        
        for i in range(len(fallback_order)):
            next_index = (current_index + i + 1) % len(fallback_order)
            next_provider = fallback_order[next_index]
            
            try:
                self.current_model = self._create_model(next_provider)
                self.current_provider = next_provider
                print(f"✅ Đã fallback sang {next_provider}")
                return
            except Exception as e:
                print(f"⚠️ Không thể fallback sang {next_provider}: {e}")
                continue
        
        raise RuntimeError("Không có provider nào khả dụng!")
    
    def invoke(self, messages, **kwargs):
        """Gọi model với retry và fallback"""
        max_retries = 3
        
        for attempt in range(max_retries):
            try:
                response = self.current_model.invoke(messages, **kwargs)
                return response
            
            except Exception as e:
                error_msg = str(e).lower()
                
                # Rate limit hoặc quota exceeded
                if 'rate limit' in error_msg or 'quota' in error_msg or '429' in error_msg:
                    print(f"⚠️ Rate limit cho {self.current_provider}, thử rotate key...")
                    self.api_key_manager.rotate_key(self.current_provider)
                    self.current_model = self._create_model(self.current_provider)
                
                # API key invalid
                elif 'api key' in error_msg or '401' in error_msg or '403' in error_msg:
                    print(f"❌ API key không hợp lệ cho {self.current_provider}")
                    self._fallback_to_next_provider()
                
                # Lỗi khác
                else:
                    if attempt == max_retries - 1:
                        raise
                    print(f"⚠️ Lỗi khi gọi {self.current_provider}: {e}, retry {attempt + 1}/{max_retries}")
        
        raise RuntimeError("Đã vượt quá số lần retry")
    
    def get_available_models(self, provider: str) -> list:
        """Lấy danh sách models của provider"""
        if provider in self.SUPPORTED_PROVIDERS:
            return self.SUPPORTED_PROVIDERS[provider]['models']
        return []
    
    def get_current_info(self) -> Dict:
        """Lấy thông tin model hiện tại"""
        if not self.current_model:
            return {'provider': None, 'model': None, 'status': 'No model initialized'}
        
        provider_settings = self.config['provider_settings'].get(self.current_provider, {})
        return {
            'provider': self.current_provider,
            'model': provider_settings.get('model', 'unknown'),
            'temperature': provider_settings.get('temperature', 0.7),
            'status': 'active'
        }
    
    def _save_config(self):
        """Lưu config"""
        with open(self.config_path, 'w', encoding='utf-8') as f:
            yaml.dump(self.config, f, default_flow_style=False)
    
    def update_settings(self, provider: str, settings: Dict):
        """Cập nhật settings cho provider"""
        if provider not in self.config['provider_settings']:
            self.config['provider_settings'][provider] = {}
        
        self.config['provider_settings'][provider].update(settings)
        self._save_config()
        
        # Refresh model nếu đang dùng provider này
        if provider == self.current_provider:
            self.current_model = self._create_model(provider)