# Embeddings: create and manage text embeddings
"""
Embeddings Handler - Tạo embeddings cho documents (Google only)
File: src/data_processing/embeddings.py
"""
from typing import List, Optional
import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings


class EmbeddingManager:
    """Quản lý embeddings models (Google Generative AI)."""
    SUPPORTED_MODELS = {
        'google': {
            'embedding-001': 'models/embedding-001',
            'text-embedding-004': 'models/text-embedding-004',
        }
    }
    
    def __init__(
        self,
        provider: str = 'google',
        model_name: Optional[str] = None,
        api_key: Optional[str] = None
    ):
        """
        Args:
            provider: 'huggingface' hoặc 'google'
            model_name: Tên model cụ thể (nếu None sẽ dùng mặc định)
            api_key: API key cho Google (nếu dùng Google)
        """
        self.provider = provider
        self.model_name = model_name
        self.api_key = api_key
        self.embeddings = self._initialize_embeddings()
    
    def _initialize_embeddings(self):
        """Khởi tạo embeddings model"""
        
        if self.provider == 'google':
            if not self.api_key:
                env_key = os.environ.get('GOOGLE_API_KEY') or os.environ.get('GOOGLE_GEMINI_API_KEY')
                if env_key:
                    self.api_key = env_key
                else:
                    raise ValueError("Cần API key cho Google embeddings!")
            
            if not self.model_name:
                self.model_name = self.SUPPORTED_MODELS['google']['embedding-001']
            
            print(f"🔧 Đang khởi tạo Google embeddings: {self.model_name}")
            
            embeddings = GoogleGenerativeAIEmbeddings(
                model=self.model_name,
                google_api_key=self.api_key
            )
            
            print(f"✅ Đã khởi tạo Google embeddings!")
            return embeddings
        
        else:
            raise ValueError(f"Provider không được hỗ trợ: {self.provider}")
    
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """
        Tạo embeddings cho list texts
        
        Args:
            texts: List texts cần embed
            
        Returns:
            List embeddings vectors
        """
        print(f"🔄 Đang tạo embeddings cho {len(texts)} texts...")
        embeddings = self.embeddings.embed_documents(texts)
        print(f"✅ Đã tạo embeddings!")
        return embeddings
    
    def embed_query(self, text: str) -> List[float]:
        """
        Tạo embedding cho một query
        
        Args:
            text: Query text
            
        Returns:
            Embedding vector
        """
        return self.embeddings.embed_query(text)
    
    def get_info(self) -> dict:
        """Lấy thông tin về embeddings model"""
        return {
            'provider': self.provider,
            'model_name': self.model_name,
            'dimension': self._get_dimension()
        }
    
    def _get_dimension(self) -> int:
        """Lấy số chiều của embedding vector"""
        # Test với một câu ngắn
        test_embedding = self.embed_query("test")
        return len(test_embedding)


def get_default_embeddings(api_key: Optional[str] = None):
    """Mặc định dùng Google text-embedding-004 (nếu không, dùng embedding-001)."""
    chosen = 'models/text-embedding-004'
    try:
        return EmbeddingManager(provider='google', model_name=chosen, api_key=api_key)
    except Exception as e:
        print(f"⚠️ text-embedding-004 lỗi: {e}. Thử embedding-001...")
        return EmbeddingManager(provider='google', model_name='models/embedding-001', api_key=api_key)