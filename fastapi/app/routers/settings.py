 
# # from fastapi.app import APIRouter
# from fastapi import APIRouter

# from pydantic import BaseModel

# router = APIRouter(prefix="/settings", tags=["Settings"])


# class PromptRequest(BaseModel):
#     prompt: str


# @router.post("/system-prompt")
# def set_system_prompt(payload: PromptRequest):

#     return {
#         "message": "Prompt updated",
#         "prompt": payload.prompt,
#     }


from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.rag_pipeline import get_pipeline

router = APIRouter(prefix="/settings", tags=["Settings"])


class PromptRequest(BaseModel):
    prompt: str


@router.post("/system-prompt")
def set_system_prompt(payload: PromptRequest):
    if not payload.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt cannot be empty.")

    try:
        get_pipeline().set_system_prompt(payload.prompt)

        return {
            "message": "Prompt updated",
            "prompt": payload.prompt,
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))