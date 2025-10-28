#!/usr/bin/env python3
"""
Ingest Data Script - Import dữ liệu vào Vector Database
File: scripts/ingest_data.py

Usage:
    python scripts/ingest_data.py                    # Ingest tất cả
    python scripts/ingest_data.py --force-recreate   # Xóa DB cũ và tạo mới
    python scripts/ingest_data.py --chunk-size 500   # Custom chunk size
"""
import sys
import argparse
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.data_processing.pdf_loader import DataLoader
from src.data_processing.text_splitter import DocumentSplitter
from src.data_processing.embeddings import get_default_embeddings
from src.rag.vector_store import VectorStoreManager


def main():
    parser = argparse.ArgumentParser(description='Ingest dữ liệu vào Vector Database')
    parser.add_argument(
        '--force-recreate',
        action='store_true',
        help='Xóa DB cũ và tạo mới'
    )
    parser.add_argument(
        '--chunk-size',
        type=int,
        default=1000,
        help='Kích thước mỗi chunk (default: 1000)'
    )
    parser.add_argument(
        '--chunk-overlap',
        type=int,
        default=200,
        help='Overlap giữa các chunks (default: 200)'
    )
    parser.add_argument(
        '--data-dir',
        type=str,
        default='data/raw',
        help='Thư mục chứa dữ liệu (default: data/raw)'
    )
    
    args = parser.parse_args()
    
    print("\n" + "="*70)
    print("🔮 NUMEROLOGY CHATBOT - DATA INGESTION")
    print("="*70 + "\n")
    
    try:
        # Step 1: Load documents
        print("📂 BƯỚC 1: LOAD DOCUMENTS")
        print("-"*70)
        loader = DataLoader(data_dir=args.data_dir)
        
        # Hiển thị stats trước
        stats = loader.get_stats()
        print(f"📊 Thống kê dữ liệu:")
        print(f"   PDF files: {stats['pdf_count']}")
        print(f"   Text files: {stats['text_count']}")
        print(f"   Total files: {stats['total']}\n")
        
        if stats['total'] == 0:
            print("❌ Không có file nào để ingest!")
            print(f"   Vui lòng thêm file PDF vào: {args.data_dir}/pdfs/")
            print(f"   Hoặc file text vào: {args.data_dir}/texts/")
            sys.exit(1)
        
        documents = loader.load_all()
        
        if not documents:
            print("❌ Không load được document nào!")
            sys.exit(1)
        
        print(f"\n✅ Đã load {len(documents)} documents\n")
        
        # Step 2: Split documents
        print("✂️ BƯỚC 2: CHUNKING DOCUMENTS")
        print("-"*70)
        splitter = DocumentSplitter(
            chunk_size=args.chunk_size,
            chunk_overlap=args.chunk_overlap
        )
        chunks = splitter.split_documents(documents)
        
        if not chunks:
            print("❌ Không tạo được chunk nào!")
            sys.exit(1)
        
        # Step 3: Initialize embeddings
        print("\n🔧 BƯỚC 3: KHỞI TẠO EMBEDDINGS MODEL")
        print("-"*70)
        embeddings = get_default_embeddings()
        
        # Print embedding info
        info = embeddings.get_info()
        print(f"\n📊 Thông tin embeddings:")
        print(f"   Provider: {info['provider']}")
        print(f"   Model: {info['model_name']}")
        print(f"   Dimension: {info['dimension']}")
        
        # Step 4: Create vector store
        print("\n💾 BƯỚC 4: TẠO VECTOR DATABASE")
        print("-"*70)
        vector_manager = VectorStoreManager()
        
        vectorstore = vector_manager.create_vectorstore(
            documents=chunks,
            embeddings=embeddings.embeddings,
            force_recreate=args.force_recreate
        )
        
        if not vectorstore:
            print("❌ Không tạo được vector store!")
            sys.exit(1)
        
        # Step 5: Verify
        print("✅ BƯỚC 5: XÁC MINH")
        print("-"*70)
        stats = vector_manager.get_stats()
        print(f"📊 Vector Store Stats:")
        print(f"   Status: {stats['status']}")
        print(f"   Total documents: {stats['total_documents']}")
        print(f"   Collection: {stats['collection_name']}")
        print(f"   Location: {stats['persist_directory']}")
        
        # Test search
        print(f"\n🔍 Test search...")
        test_query = "số đường đời là gì"
        results = vectorstore.similarity_search(test_query, k=3)
        print(f"   Query: '{test_query}'")
        print(f"   Kết quả: {len(results)} documents")
        
        if results:
            print(f"\n   📄 Top result preview:")
            print(f"   {results[0].page_content[:200]}...")
        
        # Success message
        print("\n" + "="*70)
        print("🎉 HOÀN TẤT!")
        print("="*70)
        print(f"\n✅ Đã ingest thành công {stats['total_documents']} documents")
        print(f"\nBạn có thể chạy chatbot:")
        print(f"   streamlit run app/ui/streamlit_app.py")
        print("\nHoặc test RAG:")
        print(f"   python scripts/test_rag.py")
        print()
        
    except KeyboardInterrupt:
        print("\n\n⚠️ Đã dừng bởi user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ LỖI: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()