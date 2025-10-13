# RAG retriever: retrieve relevant chunks
# src/rag/retriever.py
from langchain.chains import RetrievalQA
from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate

class NumerologyRAG:
    def __init__(self, vectorstore, llm):
        self.vectorstore = vectorstore
        self.llm = llm
        
    def create_prompt_template(self):
        template = """
        Bạn là chuyên gia Thần số học với kiến thức sâu rộng.
        
        Thông tin người dùng:
        - Tên: {name}
        - Ngày sinh: {birthdate}
        - Các chỉ số thần số học:
          + Số đường đời: {life_path}
          + Số biểu đạt: {expression}
          + Số linh hồn: {soul_urge}
        
        Kiến thức tham khảo từ tài liệu:
        {context}
        
        Câu hỏi: {question}
        
        Hãy phân tích chi tiết dựa trên các chỉ số thần số học và kiến thức từ tài liệu.
        Giải thích rõ ràng, dễ hiểu, có ví dụ cụ thể.
        """
        
        return PromptTemplate(
            template=template,
            input_variables=["name", "birthdate", "life_path", "expression", 
                           "soul_urge", "context", "question"]
        )
    
    def query(self, user_info, question, k=5):
        """Truy vấn RAG"""
        # Retrieve relevant documents
        docs = self.vectorstore.similarity_search(question, k=k)
        context = "\n\n".join([doc.page_content for doc in docs])
        
        # Generate response
        prompt = self.create_prompt_template()
        chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            retriever=self.vectorstore.as_retriever(search_kwargs={"k": k}),
            chain_type_kwargs={"prompt": prompt}
        )
        
        response = chain.run({
            **user_info,
            "question": question,
            "context": context
        })
        
        return response