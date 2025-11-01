# Text splitter: chunk text for processing
"""
Text Splitter - Chia documents thành chunks
File: src/data_processing/text_splitter.py
"""
from typing import List
from langchain.schema import Document
from langchain_experimental.text_splitter import SemanticChunker
from langchain_google_genai import GoogleGenerativeAIEmbeddings


class DocumentSplitter:
    """Chia documents thành chunks nhỏ hơn (SemanticChunker)."""
    
    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
        separators: List[str] = None,
        use_semantic: bool = True,
        google_model: str = 'models/text-embedding-004',
        google_api_key: str | None = None
    ):
        """
        Args:
            chunk_size: Kích thước mỗi chunk (characters)
            chunk_overlap: Số ký tự overlap giữa các chunks
            separators: Danh sách separators ưu tiên
        """
        if use_semantic:
            # Semantic chunking dùng Google embeddings
            self.splitter = SemanticChunker(
                GoogleGenerativeAIEmbeddings(model=google_model, google_api_key=google_api_key or ''),
                breakpoint_threshold_type="percentile",
                breakpoint_threshold_amount=95,
            )
        else:
            # Fallback: giữ tham số để tương thích nếu cần
            from langchain.text_splitter import RecursiveCharacterTextSplitter
            if separators is None:
                separators = ["\n\n\n", "\n\n", "\n", ". ", "! ", "? ", "。", "；", "，", " ", ""]
            self.splitter = RecursiveCharacterTextSplitter(
                chunk_size=chunk_size,
                chunk_overlap=chunk_overlap,
                separators=separators,
                length_function=len,
                is_separator_regex=False
            )
        
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
    
    def split_documents(self, documents: List[Document]) -> List[Document]:
        """
        Chia documents thành chunks
        
        Args:
            documents: List documents cần chia
            
        Returns:
            List chunks đã được chia
        """
        if not documents:
            print("⚠️ Không có document nào để chia")
            return []
        
        print(f"\n📝 Bắt đầu chunking {len(documents)} documents...")
        print(f"   Chunk size: {self.chunk_size}")
        print(f"   Chunk overlap: {self.chunk_overlap}")
        
        chunks = self.splitter.split_documents(documents)
        
        # Thêm metadata cho chunks
        for i, chunk in enumerate(chunks):
            chunk.metadata['chunk_id'] = i
            chunk.metadata['chunk_size'] = len(chunk.page_content)
        
        print(f"✅ Đã tạo {len(chunks)} chunks")
        
        # Thống kê
        self._print_stats(documents, chunks)
        
        return chunks
    
    def _print_stats(self, original_docs: List[Document], chunks: List[Document]):
        """In thống kê về chunking"""
        total_original_chars = sum(len(doc.page_content) for doc in original_docs)
        total_chunk_chars = sum(len(chunk.page_content) for chunk in chunks)
        
        avg_chunk_size = total_chunk_chars / len(chunks) if chunks else 0
        
        print(f"\n📊 Thống kê chunking:")
        print(f"   Original documents: {len(original_docs)}")
        print(f"   Total chunks: {len(chunks)}")
        print(f"   Avg chunk size: {avg_chunk_size:.0f} chars")
        print(f"   Total original chars: {total_original_chars:,}")
        print(f"   Total chunk chars: {total_chunk_chars:,}")
        
        # Chunk size distribution
        chunk_sizes = [len(chunk.page_content) for chunk in chunks]
        min_size = min(chunk_sizes) if chunk_sizes else 0
        max_size = max(chunk_sizes) if chunk_sizes else 0
        
        print(f"   Chunk size range: {min_size} - {max_size} chars")
    
    def split_text(self, text: str) -> List[str]:
        """
        Chia một text thành chunks
        
        Args:
            text: Text cần chia
            
        Returns:
            List chunks
        """
        return self.splitter.split_text(text)