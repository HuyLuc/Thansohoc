"""
Updated Numerology Chatbot với hỗ trợ nhiều LLM providers
"""
from src.numerology.calculator import NumerologyCalculator
from src.rag.retriever import NumerologyRAG
from src.rag.vector_store import VectorStoreManager


class NumerologyChatbot:
    """Chatbot thần số học với multi-LLM support"""
    
    def __init__(self, model_manager):
        """
        Args:
            model_manager: Instance của ModelManager
        """
        self.calculator = NumerologyCalculator()
        self.model_manager = model_manager
        
        # Initialize vector store với embeddings
        self.vector_store_manager = VectorStoreManager()
        
        # Tạo embeddings để load vectorstore
        from src.data_processing.embeddings import get_default_embeddings
        
        try:
            # Khởi tạo embeddings
            # Lấy Google API key từ key manager (dùng cho Google embeddings)
            try:
                google_key = self.model_manager.api_key_manager.get_key('gemini')
            except Exception:
                google_key = None
            embeddings_manager = get_default_embeddings(api_key=google_key)
            embeddings = embeddings_manager.embeddings
            
            # Load vectorstore với embeddings
            self.vectorstore = self.vector_store_manager.load_vectorstore(embeddings)
        except Exception as e:
            # Ignore encoding errors in print
            try:
                print(f"Chua co vector store: {e}")
            except:
                pass
            self.vectorstore = None
        
        # Initialize RAG
        if self.vectorstore:
            self.rag = NumerologyRAG(
                self.vectorstore,
                self.model_manager.current_model
            )
        else:
            self.rag = None
        
        self.user_info = {}
        self.conversation_history = []
    
    def set_user_info(self, name: str, birthdate: str, nickname: str = "", gender: str = ""):
        """Lưu thông tin user và tính các chỉ số"""
        try:
            numbers = self.calculator.get_all_numbers(name, birthdate)
            self.user_info = {
                'name': name,
                'nickname': nickname,
                'gender': gender,
                'birthdate': birthdate,
                **numbers
            }
            # Reset conversation khi có user mới
            self.conversation_history = []
            return self.user_info
        except Exception as e:
            raise ValueError(f"Lỗi khi xử lý thông tin: {str(e)}")
    
    def chat(self, question: str) -> str:
        """Chat với bot"""
        if not self.user_info:
            return "⚠️ Vui lòng cung cấp tên và ngày sinh trước khi chat."
        
        try:
            # Update RAG model nếu đã thay đổi
            if self.rag:
                self.rag.llm = self.model_manager.current_model
            
            # Nếu có RAG
            if self.rag:
                response = self.rag.query(
                    self.user_info,
                    question,
                    conversation_history=self.conversation_history
                )
            else:
                # Fallback: direct LLM call
                response = self._direct_llm_query(question)
            
            # Lưu vào history
            self.conversation_history.append({
                'question': question,
                'answer': response
            })
            
            # Giới hạn history
            if len(self.conversation_history) > 10:
                self.conversation_history = self.conversation_history[-10:]
            
            return response
        
        except Exception as e:
            error_msg = str(e)
            # Kiểm tra các lỗi thường gặp
            if 'rate limit' in error_msg.lower() or '429' in error_msg:
                return "⚠️ Đã vượt giới hạn request. Hệ thống đang tự động chuyển sang API key khác..."
            elif 'api key' in error_msg.lower() or '401' in error_msg or '403' in error_msg:
                return "❌ API key không hợp lệ. Vui lòng kiểm tra lại trong tab API Keys."
            else:
                return f"❌ Lỗi: {error_msg}"
    
    def _direct_llm_query(self, question: str) -> str:
        """Query trực tiếp LLM không qua RAG"""
        from langchain.schema import HumanMessage

        # Tạo system message
        system_content = f"""
Bạn là chuyên gia Thần số học với kiến thức sâu rộng.

Thông tin người dùng:
- Tên: {self.user_info['name']}
- Ngày sinh: {self.user_info['birthdate']}
- Số đường đời: {self.user_info['life_path']}
- Số biểu đạt: {self.user_info['expression']}
- Số linh hồn: {self.user_info['soul_urge']}
- Số ngày sinh: {self.user_info['birthday']}

Hãy phân tích chi tiết dựa trên các chỉ số thần số học này.
        """

        # Một số providers không hỗ trợ SystemMessage; gộp hướng dẫn vào HumanMessage đầu tiên
        combined_human = f"""{system_content}\n\nCÂU HỎI: {question}"""
        messages = [HumanMessage(content=combined_human)]

        response = self.model_manager.invoke(messages)
        return response.content
    
    def get_full_analysis(self) -> str:
        """Phân tích tổng quan đầy đủ"""
        if not self.user_info:
            return "⚠️ Vui lòng cung cấp thông tin cá nhân trước."
        
        question = """
        Hãy phân tích tổng quan và chi tiết về:
        1. Tính cách và đặc điểm cá nhân
        2. Điểm mạnh và điểm cần phát triển
        3. Vận mệnh và hướng đi trong cuộc sống
        4. Nghề nghiệp phù hợp
        5. Các mối quan hệ (tình yêu, gia đình, bạn bè)
        6. Lời khuyên để phát triển bản thân
        
        Phân tích chi tiết, rõ ràng, dễ hiểu với ví dụ cụ thể.
        """
        
        return self.chat(question)
    
    def get_compatibility(self, partner_name: str, partner_birthdate: str) -> str:
        """Phân tích tương hợp với người khác"""
        if not self.user_info:
            return "⚠️ Vui lòng cung cấp thông tin của bạn trước."
        
        try:
            partner_numbers = self.calculator.get_all_numbers(
                partner_name,
                partner_birthdate
            )
            
            question = f"""
            Phân tích mức độ tương hợp giữa tôi và {partner_name} (sinh ngày {partner_birthdate}).
            
            Thông tin đối phương:
            - Số đường đời: {partner_numbers['life_path']}
            - Số biểu đạt: {partner_numbers['expression']}
            - Số linh hồn: {partner_numbers['soul_urge']}
            
            Hãy phân tích:
            1. Mức độ hòa hợp tổng thể
            2. Điểm chung và khác biệt
            3. Thế mạnh của mối quan hệ
            4. Thách thức có thể gặp phải
            5. Lời khuyên để duy trì mối quan hệ tốt đẹp
            """
            
            return self.chat(question)
        
        except Exception as e:
            return f"❌ Lỗi: {str(e)}"
    
    def get_year_forecast(self, year: int) -> str:
        """Dự báo cho một năm cụ thể"""
        if not self.user_info:
            return "⚠️ Vui lòng cung cấp thông tin cá nhân trước."
        
        # Tính Personal Year Number
        from datetime import datetime
        birthdate = datetime.strptime(self.user_info['birthdate'], "%d/%m/%Y")
        
        day = self.calculator.reduce_to_single_digit(birthdate.day)
        month = self.calculator.reduce_to_single_digit(birthdate.month)
        year_reduced = self.calculator.reduce_to_single_digit(year)
        
        personal_year = self.calculator.reduce_to_single_digit(
            day + month + year_reduced
        )
        
        question = f"""
        Phân tích dự báo cho năm {year}.
        Số năm cá nhân của tôi là: {personal_year}
        
        Hãy phân tích:
        1. Chủ đề chính của năm
        2. Cơ hội và thách thức
        3. Lĩnh vực nên tập trung
        4. Thời điểm thuận lợi trong năm
        5. Lời khuyên và hướng dẫn
        """
        
        return self.chat(question)
    
    def clear_history(self):
        """Xóa lịch sử hội thoại"""
        self.conversation_history = []
    
    def get_provider_info(self) -> dict:
        """Lấy thông tin provider đang dùng"""
        return self.model_manager.get_current_info()