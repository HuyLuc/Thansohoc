# PDF loader: extract text from PDF files
# src/data_processing/pdf_loader.py
from langchain.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
import os

class DataProcessor:
    def __init__(self, data_dir="data/raw"):
        self.data_dir = data_dir
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
    
    def load_documents(self):
        documents = []
        
        # Load PDFs
        pdf_dir = os.path.join(self.data_dir, "pdfs")
        for file in os.listdir(pdf_dir):
            if file.endswith('.pdf'):
                loader = PyPDFLoader(os.path.join(pdf_dir, file))
                documents.extend(loader.load())
        
        # Load text files
        text_dir = os.path.join(self.data_dir, "texts")
        for file in os.listdir(text_dir):
            if file.endswith('.txt'):
                loader = TextLoader(os.path.join(text_dir, file))
                documents.extend(loader.load())
        
        return documents
    
    def process_documents(self):
        docs = self.load_documents()
        chunks = self.text_splitter.split_documents(docs)
        return chunks