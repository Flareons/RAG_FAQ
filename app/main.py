import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI

from langchain_community.vectorstores import FAISS

from app.rag.llm.chat_model import generate_chat_model
from app.rag.llm.embedding_model import generate_embedding_model
from app.routes import chat_function

from langchain_chroma import Chroma
import chromadb

# Load biến môi trường từ file .env
load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Khởi tạo tài nguyên khi ứng dụng khởi động
    gemini_api_key = os.getenv("GEMINI_API_KEY")

    # Khởi tạo mô hình chat
    chat_model = generate_chat_model(gemini_api_key)
    app.state.chat_model = chat_model

    #Khởi tạo mô hình embedding
    embedding_model = generate_embedding_model(gemini_api_key)
    app.state.embedding_model = embedding_model

    #Kết nối đến vector database FAISS
    # vector_store = FAISS.load_local("faiss_db", embedding_model, allow_dangerous_deserialization=True)
    client = chromadb.PersistentClient(path="D:/RAG_FAQ/faiss_db")
    vector_store = Chroma(
        client=client,
        collection_name="example_collection",
        embedding_function=embedding_model,
    )

    app.state.vector_store = vector_store

    yield

# Khởi tạo ứng dụng FastAPI
app = FastAPI(lifespan=lifespan)

# Đăng ký router
app.include_router(chat_function.router)