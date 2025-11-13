from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.ai.chat_dto import ChatRequestDTO, ChatResponseDTO
from app.services.ai.chat_service import generate_ai_response

router = APIRouter(prefix="/chat", tags=["AI Assistant"])

@router.post("/", response_model=ChatResponseDTO)
async def chat_with_ai(request: ChatRequestDTO, db: AsyncSession = Depends(get_db)):
    answer = await generate_ai_response(request.message, db)
    return ChatResponseDTO(answer=answer)
