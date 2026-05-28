 
# from fastapi.app import APIRouter
from fastapi import APIRouter

from pydantic import BaseModel

router = APIRouter(prefix="/settings", tags=["Settings"])


class PromptRequest(BaseModel):
    prompt: str


@router.post("/system-prompt")
def set_system_prompt(payload: PromptRequest):

    return {
        "message": "Prompt updated",
        "prompt": payload.prompt,
    }