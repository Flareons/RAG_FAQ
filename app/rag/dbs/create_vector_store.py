from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, CSVLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores.utils import DistanceStrategy
from langchain_chroma import Chroma
from uuid import uuid4

load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")

embedding_model = GoogleGenerativeAIEmbeddings(
    model="models/text-embedding-004",
    google_api_key=gemini_api_key
)

documents = []
files = [f for f in os.listdir('D:/RAG_FAQ/app/rag/dbs/data') if f.endswith(".pdf") or f.endswith(".docx") or f.endswith(".csv")]
for file in files:
    if file.endswith(".pdf"):
        pdf_path = os.path.join('D:/RAG_FAQ/app/rag/dbs/data', file)
        loader = PyPDFLoader(pdf_path)
        documents.extend(loader.load())

    elif file.endswith(".csv"):
        csv_path =  os.path.join('D:/RAG_FAQ/app/rag/dbs/data', file)
        loader = CSVLoader(csv_path, encoding='utf-8')
        documents.extend(loader.load())

    elif file.endswith(".docx"):
        docx_path = os.path.join('D:/RAG_FAQ/app/rag/dbs/data', file)
        loader = Docx2txtLoader(docx_path)
        documents.extend(loader.load())
    
# text_splitter = RecursiveCharacterTextSplitter(
#     chunk_size=256, chunk_overlap=64
# )

# chunks = text_splitter.split_documents(documents)
vector_store = Chroma(
    collection_name="example_collection",
    embedding_function=embedding_model,
    persist_directory="D:/RAG_FAQ/faiss_db",
)

uuids = [str(uuid4()) for _ in range(len(documents))]
vector_store.add_documents(documents=documents, ids=uuids)
# vector_store = FAISS.from_documents(documents, embedding_model, distance_strategy = DistanceStrategy.COSINE)

# vector_store.save_local("faiss_db")

print("Hoàn thành tạo và lưu trữ vector store.")