from pydantic import BaseModel


class ChatMessage(BaseModel):
    role: str
    content: str


# class AskRequest(BaseModel):
#     question: str
#     history: list[ChatMessage] = []
#     use_hyde: bool = False

class AskRequest(BaseModel):
    question: str
    history: list[ChatMessage] = []
    use_hyde: bool = False
    evaluate: bool = False
    expected_keywords: list[str] = []
