# Test RAG pipeline
#!/usr/bin/env python3
"""
Test RAG Script - Test hệ thống RAG
File: scripts/test_rag.py

Usage:
    python scripts/test_rag.py
"""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.data_processing.embeddings import get_default_embeddings
from src.rag.vector_store import VectorStoreManager


def test_search(vectorstore, queries):
    """Test search với nhiều queries"""
    print("\n" + "="*70)
    print("🔍 TEST SIMILARITY SEARCH")
    print("="*70 + "\n")
    
    for i, query in enumerate(queries, 1):
        print(f"Query {i}: '{query}'")
        print("-"*70)
        
        results = vectorstore.similarity_search_with_score(query, k=3)
        
        for j, (doc, score) in enumerate(results, 1):
            source = doc.metadata.get('source', 'Unknown')
            content_preview = doc.page_content[:150].replace('\n', ' ')
            
            print(f"\n  [{j}] Score: {score:.4f} | Source: {source}")
            print(f"      {content_preview}...")
        
        print("\n")


def main():
    print("\n" + "="*70)
    print("🔮 TEST RAG SYSTEM")
    print("="*70 + "\n")
    
    try:
        # 1. Load embeddings
        print("🔧 Đang load embeddings model...")
        embeddings = get_default_embeddings()
        print(f"✅ Đã load: {embeddings.model_name}\n")
        
        # 2. Load vector store
        print("📂 Đang load vector store...")
        vector_manager = VectorStoreManager()
        vectorstore = vector_manager.load_vectorstore(embeddings.embeddings)
        
        if not vectorstore:
            print("\n❌ Chưa có vector store!")
            print("   Chạy lệnh: python scripts/ingest_data.py")
            sys.exit(1)
        
        stats = vector_manager.get_stats()
        print(f"✅ Đã load vector store: {stats['total_documents']} documents\n")
        
        # 3. Test queries
        test_queries = [
            "số đường đời là gì",
            "ý nghĩa của số 1",
            "tính cách người có số đường đời 7",
            "nghề nghiệp phù hợp với số 5",
            "số chủ đạo 11 có đặc điểm gì"
        ]
        
        test_search(vectorstore, test_queries)
        
        # 4. Stats
        print("="*70)
        print("📊 THỐNG KÊ VECTOR STORE")
        print("="*70)
        print(f"Total documents: {stats['total_documents']}")
        print(f"Collection: {stats['collection_name']}")
        print(f"Location: {stats['persist_directory']}")
        print()
        
        print("✅ Test hoàn tất!")
        print("\nBạn có thể chạy chatbot:")
        print("   streamlit run app/ui/streamlit_app.py")
        print()
        
    except Exception as e:
        print(f"\n❌ LỖI: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()