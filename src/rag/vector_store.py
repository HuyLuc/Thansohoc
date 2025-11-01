"""
Vector Store Manager - Quản lý ChromaDB vector database
File: src/rag/vector_store.py
"""
import os
from typing import List, Optional
from pathlib import Path
from langchain_community.vectorstores import Chroma
from langchain.schema import Document


class VectorStoreManager:
    """Quản lý ChromaDB vector store"""
    
    def __init__(
        self,
        persist_directory: str = "data/vectordb/chroma",
        collection_name: str = "numerology_knowledge"
    ):
        """
        Args:
            persist_directory: Thư mục lưu trữ vector DB
            collection_name: Tên collection trong ChromaDB
        """
        self.persist_directory = Path(persist_directory)
        self.collection_name = collection_name
        self.vectorstore = None
        
        # Tạo thư mục nếu chưa có
        self.persist_directory.mkdir(parents=True, exist_ok=True)
    
    def create_vectorstore(
        self,
        documents: List[Document],
        embeddings,
        force_recreate: bool = False
    ):
        """
        Tạo hoặc update vector store với documents mới
        
        Args:
            documents: List documents cần thêm vào
            embeddings: Embeddings model
            force_recreate: Nếu True, xóa DB cũ và tạo mới
            
        Returns:
            Chroma vectorstore instance
        """
        # Lọc bỏ documents rỗng/trắng để tránh lỗi embedding "content must not be empty"
        documents = [
            doc for doc in (documents or [])
            if getattr(doc, 'page_content', None) and str(doc.page_content).strip()
        ]

        if not documents:
            print("⚠️ Không có document nào để tạo vector store")
            return None
        
        print("\n" + "="*70)
        print("🔮 TẠO VECTOR STORE")
        print("="*70)
        
        # Kiểm tra xem DB đã tồn tại chưa
        db_exists = (self.persist_directory / "chroma.sqlite3").exists()
        
        if db_exists and not force_recreate:
            print(f"⚠️ Vector store đã tồn tại tại {self.persist_directory}")
            print(f"   Đang thêm {len(documents)} documents mới...")
            
            # Load existing và add documents
            self.vectorstore = Chroma(
                persist_directory=str(self.persist_directory),
                embedding_function=embeddings,
                collection_name=self.collection_name
            )
            
            # Add new documents
            self.vectorstore.add_documents(documents)
            
        else:
            if force_recreate and db_exists:
                print(f"🗑️ Đang xóa vector store cũ...")
                self._delete_vectorstore()
            
            print(f"📝 Đang tạo vector store mới với {len(documents)} documents...")
            print(f"   Collection: {self.collection_name}")
            print(f"   Location: {self.persist_directory}")
            
            self.vectorstore = Chroma.from_documents(
                documents=documents,
                embedding=embeddings,
                persist_directory=str(self.persist_directory),
                collection_name=self.collection_name
            )
        
        print(f"\n✅ Đã tạo/cập nhật vector store!")
        print(f"   Total documents: {self.vectorstore._collection.count()}")
        print("="*70 + "\n")
        
        return self.vectorstore
    
    def load_vectorstore(self, embeddings) -> Optional[Chroma]:
        """
        Load vector store từ disk
        
        Args:
            embeddings: Embeddings model (phải giống với lúc tạo)
            
        Returns:
            Chroma vectorstore hoặc None nếu không tồn tại
        """
        db_file = self.persist_directory / "chroma.sqlite3"
        
        if not db_file.exists():
            try:
                print(f"Chua co vector store tai {self.persist_directory}")
                print(f"   Chay 'python scripts/ingest_data.py' de tao vector store")
            except:
                pass
            return None
        
        try:
            print(f"Dang load vector store tu {self.persist_directory}...")
        except:
            pass
        
        try:
            self.vectorstore = Chroma(
                persist_directory=str(self.persist_directory),
                embedding_function=embeddings,
                collection_name=self.collection_name
            )
            
            doc_count = self.vectorstore._collection.count()
            try:
                print(f"Da load vector store voi {doc_count} documents")
            except:
                pass
            
            return self.vectorstore
            
        except Exception as e:
            try:
                print(f"Loi khi load vector store: {e}")
            except:
                pass
            return None
    
    def similarity_search(
        self,
        query: str,
        k: int = 5,
        filter: Optional[dict] = None
    ) -> List[Document]:
        """
        Tìm kiếm documents tương tự với query
        
        Args:
            query: Query text
            k: Số lượng kết quả trả về
            filter: Metadata filter (optional)
            
        Returns:
            List documents tương tự nhất
        """
        if not self.vectorstore:
            raise ValueError("Vector store chưa được khởi tạo!")
        
        results = self.vectorstore.similarity_search(
            query=query,
            k=k,
            filter=filter
        )
        
        return results
    
    def similarity_search_with_score(
        self,
        query: str,
        k: int = 5,
        filter: Optional[dict] = None
    ) -> List[tuple]:
        """
        Tìm kiếm documents kèm theo similarity score
        
        Returns:
            List of (Document, score) tuples
        """
        if not self.vectorstore:
            raise ValueError("Vector store chưa được khởi tạo!")
        
        results = self.vectorstore.similarity_search_with_score(
            query=query,
            k=k,
            filter=filter
        )
        
        return results
    
    def _delete_vectorstore(self):
        """Xóa vector store hiện tại"""
        import shutil
        
        if self.persist_directory.exists():
            shutil.rmtree(self.persist_directory)
            self.persist_directory.mkdir(parents=True, exist_ok=True)
            print(f"✅ Đã xóa vector store")
    
    def get_stats(self) -> dict:
        """Lấy thống kê về vector store"""
        if not self.vectorstore:
            return {
                'status': 'not_loaded',
                'total_documents': 0
            }
        
        return {
            'status': 'loaded',
            'total_documents': self.vectorstore._collection.count(),
            'collection_name': self.collection_name,
            'persist_directory': str(self.persist_directory)
        }