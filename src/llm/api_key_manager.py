"""
API Key Manager - Quản lý API keys cho nhiều LLM providers
"""
import yaml
import json
import os
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime
import hashlib


class APIKeyManager:
    """Quản lý API keys từ nhiều nguồn"""
    
    def __init__(self, config_path: str = "configs/api_keys.yaml"):
        self.config_path = config_path
        self.keys = self._load_keys()
        self.usage_log = self._load_usage_log()
    
    def _load_keys(self) -> Dict:
        """Load API keys từ file YAML"""
        if not os.path.exists(self.config_path):
            # Tạo template nếu chưa có
            self._create_template()
            return {}
        
        with open(self.config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f) or {}
    
    def _create_template(self):
        """Tạo file template API keys"""
        template = {
            'openai': {
                'keys': [],
                'current_index': 0,
                'enabled': True
            },
            'gemini': {
                'keys': [],
                'current_index': 0,
                'enabled': True
            },
            'groq': {
                'keys': [],
                'current_index': 0,
                'enabled': True
            },
            'deepseek': {
                'keys': [],
                'current_index': 0,
                'enabled': True
            },
            'anthropic': {
                'keys': [],
                'current_index': 0,
                'enabled': False
            }
        }
        
        os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
        with open(self.config_path, 'w', encoding='utf-8') as f:
            yaml.dump(template, f, default_flow_style=False)
    
    def _load_usage_log(self) -> Dict:
        """Load log sử dụng API"""
        log_path = "configs/api_usage.json"
        if os.path.exists(log_path):
            with open(log_path, 'r') as f:
                return json.load(f)
        return {}
    
    def _save_usage_log(self):
        """Lưu log sử dụng"""
        log_path = "configs/api_usage.json"
        with open(log_path, 'w') as f:
            json.dump(self.usage_log, f, indent=2)
    
    def add_key(self, provider: str, api_key: str):
        """Thêm API key mới"""
        if provider not in self.keys:
            self.keys[provider] = {
                'keys': [],
                'current_index': 0,
                'enabled': True
            }
        
        # Mã hóa một phần key để hiển thị
        masked_key = self._mask_key(api_key)
        
        # Kiểm tra key đã tồn tại chưa
        if api_key not in self.keys[provider]['keys']:
            self.keys[provider]['keys'].append(api_key)
            self._save_keys()
            return f"✅ Đã thêm key cho {provider}: {masked_key}"
        return f"⚠️ Key đã tồn tại cho {provider}"
    
    def remove_key(self, provider: str, index: int):
        """Xóa API key"""
        if provider in self.keys and 0 <= index < len(self.keys[provider]['keys']):
            removed = self.keys[provider]['keys'].pop(index)
            # Reset index nếu cần
            if self.keys[provider]['current_index'] >= len(self.keys[provider]['keys']):
                self.keys[provider]['current_index'] = 0
            self._save_keys()
            return f"✅ Đã xóa key: {self._mask_key(removed)}"
        return "❌ Không tìm thấy key"
    
    def get_key(self, provider: str) -> Optional[str]:
        """Lấy API key hiện tại"""
        if provider not in self.keys or not self.keys[provider]['enabled']:
            return None
        
        keys = self.keys[provider]['keys']
        if not keys:
            return None
        
        current_index = self.keys[provider]['current_index']
        return keys[current_index]
    
    def rotate_key(self, provider: str):
        """Chuyển sang key tiếp theo"""
        if provider not in self.keys:
            return
        
        keys = self.keys[provider]['keys']
        if len(keys) <= 1:
            return
        
        current = self.keys[provider]['current_index']
        self.keys[provider]['current_index'] = (current + 1) % len(keys)
        self._save_keys()
        
        # Log rotation
        self._log_rotation(provider)
    
    def get_all_keys(self, provider: str) -> List[str]:
        """Lấy tất cả keys của provider (đã mask)"""
        if provider not in self.keys:
            return []
        
        return [self._mask_key(key) for key in self.keys[provider]['keys']]
    
    def get_available_providers(self) -> List[str]:
        """Lấy danh sách providers có sẵn"""
        return [
            provider for provider, config in self.keys.items()
            if config['enabled'] and config['keys']
        ]
    
    def toggle_provider(self, provider: str):
        """Bật/tắt provider"""
        if provider in self.keys:
            self.keys[provider]['enabled'] = not self.keys[provider]['enabled']
            self._save_keys()
    
    def _mask_key(self, key: str) -> str:
        """Mask API key để hiển thị an toàn"""
        if len(key) <= 8:
            return "*" * len(key)
        return f"{key[:4]}...{key[-4:]}"
    
    def _save_keys(self):
        """Lưu keys vào file"""
        with open(self.config_path, 'w', encoding='utf-8') as f:
            yaml.dump(self.keys, f, default_flow_style=False)
    
    def _log_rotation(self, provider: str):
        """Log khi rotate key"""
        if provider not in self.usage_log:
            self.usage_log[provider] = []
        
        self.usage_log[provider].append({
            'timestamp': datetime.now().isoformat(),
            'action': 'rotate',
            'key_index': self.keys[provider]['current_index']
        })
        self._save_usage_log()
    
    def get_status(self) -> Dict:
        """Lấy trạng thái tất cả providers"""
        status = {}
        for provider, config in self.keys.items():
            status[provider] = {
                'enabled': config['enabled'],
                'total_keys': len(config['keys']),
                'current_index': config['current_index'],
                'current_key': self._mask_key(
                    config['keys'][config['current_index']]
                ) if config['keys'] else None
            }
        return status