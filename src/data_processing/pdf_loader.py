"""
PDF Loader - Load documents từ PDF và Text files
File: src/data_processing/pdf_loader.py
"""
import os
from typing import List
from pathlib import Path
from langchain.document_loaders import PyPDFLoader, TextLoader, DirectoryLoader
from langchain.schema import Document


class DataLoader:
    """Load dữ liệu từ PDF và Text files"""
    
    def __init__(self, data_dir: str = "data/raw"):
        self.data_dir = Path(data_dir)
        self.pdf_dir = self.data_dir / "pdfs"
        self.text_dir = self.data_dir / "texts"
    
    def load_pdfs(self) -> List[Document]:
        """Load tất cả PDF files"""
        documents = []
        
        if not self.pdf_dir.exists():
            print(f"⚠️ Thư mục {self.pdf_dir} không tồn tại")
            return documents
        
        pdf_files = list(self.pdf_dir.glob("*.pdf"))
        
        if not pdf_files:
            print(f"⚠️ Không có file PDF nào trong {self.pdf_dir}")
            return documents
        
        print(f"📚 Đang load {len(pdf_files)} file PDF...")
        
        for pdf_file in pdf_files:
            try:
                loader = PyPDFLoader(str(pdf_file))
                docs = loader.load()
                
                # Thêm metadata
                for doc in docs:
                    doc.metadata['source'] = pdf_file.name
                    doc.metadata['type'] = 'pdf'
                
                documents.extend(docs)
                print(f"  ✅ {pdf_file.name}: {len(docs)} pages")
                
            except Exception as e:
                print(f"  ❌ Lỗi khi load {pdf_file.name}: {e}")
        
        return documents
    
    def load_texts(self) -> List[Document]:
        """Load tất cả text files"""
        documents = []
        
        if not self.text_dir.exists():
            print(f"⚠️ Thư mục {self.text_dir} không tồn tại")
            return documents
        
        text_files = list(self.text_dir.glob("*.txt"))
        
        if not text_files:
            print(f"⚠️ Không có file text nào trong {self.text_dir}")
            return documents
        
        print(f"📄 Đang load {len(text_files)} file text...")
        
        for text_file in text_files:
            try:
                loader = TextLoader(str(text_file), encoding='utf-8')
                docs = loader.load()
                
                # Thêm metadata
                for doc in docs:
                    doc.metadata['source'] = text_file.name
                    doc.metadata['type'] = 'text'
                
                documents.extend(docs)
                print(f"  ✅ {text_file.name}")
                
            except Exception as e:
                print(f"  ❌ Lỗi khi load {text_file.name}: {e}")
        
        return documents
    
    def load_all(self) -> List[Document]:
        """Load tất cả documents (PDF + Text)"""
        print("\n" + "="*70)
        print("📂 BẮT ĐẦU LOAD DỮ LIỆU")
        print("="*70 + "\n")
        
        all_docs = []
        
        # Load PDFs
        pdf_docs = self.load_pdfs()
        all_docs.extend(pdf_docs)
        
        # Load Texts
        text_docs = self.load_texts()
        all_docs.extend(text_docs)
        
        print(f"\n{'='*70}")
        print(f"✅ HOÀN TẤT: Đã load {len(all_docs)} documents")
        print(f"   - PDF: {len(pdf_docs)} documents")
        print(f"   - Text: {len(text_docs)} documents")
        print("="*70 + "\n")
        
        return all_docs
    
    def get_stats(self) -> dict:
        """Lấy thống kê về dữ liệu"""
        stats = {
            'pdf_count': len(list(self.pdf_dir.glob("*.pdf"))) if self.pdf_dir.exists() else 0,
            'text_count': len(list(self.text_dir.glob("*.txt"))) if self.text_dir.exists() else 0,
        }
        stats['total'] = stats['pdf_count'] + stats['text_count']
        return stats