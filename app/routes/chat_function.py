from fastapi import APIRouter, Request, HTTPException
from pydantic import BaseModel
from app.rag.utils.rag_pipeline import generate_response

router = APIRouter(
    prefix="/chat",
    tags=["chat"],
)

class ChatRequest(BaseModel):
    message: str

@router.get("/")
async def read_root():
    return {"message": "Chat API is running"}

@router.post("/FAQ")
async def chat_FAQ(request: Request, chat_request: ChatRequest):
    chat_model = request.app.state.chat_model
    user_message = chat_request.message
    vector_store = request.app.state.vector_store
    try:
        response = generate_response(chat_model, user_message, vector_store)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

        
    



