# Ingest data into pipeline
# scripts/ingest_data.py
from src.data_processing.pdf_loader import DataProcessor
from src.rag.vector_store import VectorStoreManager

def main():
    print("📚 Loading documents...")
    processor = DataProcessor()
    documents = processor.process_documents()
    print(f"✅ Loaded {len(documents)} chunks")
    
    print("🔮 Creating vector store...")
    vector_manager = VectorStoreManager()
    vectorstore = vector_manager.create_vectorstore(documents)
    print("✅ Vector store created!")

if __name__ == "__main__":
    main()