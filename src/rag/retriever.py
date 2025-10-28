"""
RAG Retriever - Hệ thống truy vấn RAG
File: src/rag/retriever.py
"""
from typing import List, Dict, Optional
from langchain.schema import Document, HumanMessage, SystemMessage
from langchain.prompts import PromptTemplate


class NumerologyRAG:
    """RAG system cho Numerology Chatbot"""
    
    def __init__(self, vectorstore, llm):
        """
        Args:
            vectorstore: ChromaDB vectorstore
            llm: LLM model instance
        """
        self.vectorstore = vectorstore
        self.llm = llm
        self.prompt_template = self._create_prompt_template()
    
    def _create_prompt_template(self) -> PromptTemplate:
        """Tạo prompt template cho RAG"""
        template = """Bạn là chuyên gia Thần số học với kiến thức sâu rộng về numerology.

THÔNG TIN NGƯỜI DÙNG:
- Tên: {name}
- Ngày sinh: {birthdate}
- Số đường đời (Life Path): {life_path}
- Số biểu đạt (Expression): {expression}
- Số linh hồn (Soul Urge): {soul_urge}
- Số ngày sinh (Birthday): {birthday}

KIẾN THỨC THAM KHẢO:
{context}

CÂU HỎI: {question}

HƯỚNG DẪN TRẢ LỜI:
1. Phân tích dựa trên các chỉ số thần số học của người dùng
2. Kết hợp kiến thức từ tài liệu tham khảo
3. Giải thích rõ ràng, dễ hiểu, có ví dụ cụ thể
4. Đưa ra lời khuyên thực tế và hữu ích
5. Trả lời bằng tiếng Việt, giọng điệu thân thiện và chuyên nghiệp

TRẢ LỜI:"""
        
        return PromptTemplate(
            template=template,
            input_variables=[
                "name", "birthdate", "life_path", "expression",
                "soul_urge", "birthday", "context", "question"
            ]
        )
    
    def query(
        self,
        user_info: Dict,
        question: str,
        k: int = 5,
        conversation_history: Optional[List[Dict]] = None
    ) -> str:
        """
        Truy vấn RAG với câu hỏi
        
        Args:
            user_info: Thông tin người dùng (name, birthdate, các chỉ số)
            question: Câu hỏi của user
            k: Số lượng documents retrieve
            conversation_history: Lịch sử hội thoại (optional)
            
        Returns:
            Câu trả lời từ LLM
        """
        # 1. Retrieve relevant documents
        print(f"🔍 Đang tìm kiếm {k} documents liên quan...")
        docs = self.vectorstore.similarity_search(question, k=k)
        
        if not docs:
            print("⚠️ Không tìm thấy documents liên quan")
            context = "Không có thông tin tham khảo."
        else:
            print(f"✅ Đã tìm thấy {len(docs)} documents")
            context = self._format_context(docs)
        
        # 2. Build prompt
        prompt_input = {
            **user_info,
            "context": context,
            "question": question
        }
        
        prompt_text = self.prompt_template.format(**prompt_input)
        
        # 3. Add conversation history nếu có
        messages = []
        
        if conversation_history:
            for turn in conversation_history[-3:]:  # Chỉ lấy 3 turn gần nhất
                messages.append(HumanMessage(content=turn['question']))
                messages.append(SystemMessage(content=turn['answer']))
        
        messages.append(HumanMessage(content=prompt_text))
        
        # 4. Generate response
        print(f"🤖 Đang tạo câu trả lời...")
        response = self.llm.invoke(messages)
        
        return response.content
    
    def _format_context(self, docs: List[Document]) -> str:
        """Format documents thành context string"""
        context_parts = []
        
        for i, doc in enumerate(docs, 1):
            source = doc.metadata.get('source', 'Unknown')
            content = doc.page_content.strip()
            
            context_parts.append(f"[Tài liệu {i} - {source}]\n{content}")
        
        return "\n\n".join(context_parts)
    
    def query_with_scores(
        self,
        user_info: Dict,
        question: str,
        k: int = 5
    ) -> tuple:
        """
        Truy vấn RAG và trả về kèm scores
        
        Returns:
            (answer, retrieved_docs_with_scores)
        """
        # Retrieve với scores
        docs_with_scores = self.vectorstore.similarity_search_with_score(question, k=k)
        
        # Lấy chỉ documents
        docs = [doc for doc, score in docs_with_scores]
        
        # Format context
        context = self._format_context(docs)
        
        # Build prompt
        prompt_input = {
            **user_info,
            "context": context,
            "question": question
        }
        
        prompt_text = self.prompt_template.format(**prompt_input)
        
        # Generate
        messages = [HumanMessage(content=prompt_text)]
        response = self.llm.invoke(messages)
        
        return response.content, docs_with_scores
    
    def get_relevant_docs(
        self,
        question: str,
        k: int = 5,
        include_scores: bool = False
    ):
        """
        Chỉ retrieve documents, không generate answer
        
        Args:
            question: Query
            k: Số documents
            include_scores: Có trả về scores không
            
        Returns:
            List documents hoặc list (doc, score) tuples
        """
        if include_scores:
            return self.vectorstore.similarity_search_with_score(question, k=k)
        else:
            return self.vectorstore.similarity_search(question, k=k)