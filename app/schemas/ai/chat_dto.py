from pydantic import BaseModel, Field


class ChatRequestDTO(BaseModel):

    message: str = Field(..., min_length=1, description="User's message to the assistant")

class ChatResponseDTO(BaseModel):

    answer: str