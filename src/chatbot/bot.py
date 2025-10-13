# Main chatbot logic
# src/chatbot/bot.py
from src.numerology.calculator import NumerologyCalculator
from src.rag.retriever import NumerologyRAG
from src.rag.vector_store import VectorStoreManager
from langchain.chat_models import ChatOpenAI

class NumerologyChatbot:
    def __init__(self, openai_api_key):
        self.calculator = NumerologyCalculator()
        self.vector_store_manager = VectorStoreManager()
        self.vectorstore = self.vector_store_manager.load_vectorstore()
        
        self.llm = ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0.7,
            openai_api_key=openai_api_key
        )
        
        self.rag = NumerologyRAG(self.vectorstore, self.llm)
        self.user_info = {}
    
    def set_user_info(self, name, birthdate):
        """Lưu thông tin user"""
        numbers = self.calculator.get_all_numbers(name, birthdate)
        self.user_info = {
            'name': name,
            'birthdate': birthdate,
            **numbers
        }
        return self.user_info
    
    def chat(self, question):
        """Chat với bot"""
        if not self.user_info:
            return "Vui lòng cung cấp tên và ngày sinh trước."
        
        response = self.rag.query(self.user_info, question)
        return response
    
    def get_full_analysis(self):
        """Phân tích tổng quan"""
        question = "Hãy phân tích tổng quan về tính cách, vận mệnh và hướng phát triển của tôi."
        return self.chat(question)