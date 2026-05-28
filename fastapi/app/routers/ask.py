 
# # from fastapi.app import APIRouter
# from fastapi import APIRouter

# from pydantic import BaseModel

# router = APIRouter(prefix="/ask", tags=["Ask"])


# class AskRequest(BaseModel):
#     question: str
#     use_hyde: bool = False


# @router.post("")
# def ask_question(payload: AskRequest):

#     # προσωρινό fake response
#     return {
#         "answer": f"You asked: {payload.question}",
#         "sources": [
#             {
#                 "source": "demo.txt",
#                 "chunk": "Example retrieved chunk",
#                 "score": 0.92,
#             }
#         ],
#         "token_info": "125 tokens",
#     }



from fastapi import APIRouter, HTTPException
from app.services.rag_pipeline import get_pipeline
from app.model.conversation import AskRequest

router = APIRouter(prefix="/ask", tags=["Ask"])


# class ChatMessage(BaseModel):
#     role: str
#     content: str


# # class AskRequest(BaseModel):
# #     question: str
# #     history: list[ChatMessage] = []
# #     use_hyde: bool = False

# class AskRequest(BaseModel):
#     question: str
#     history: list[ChatMessage] = []
#     use_hyde: bool = False
#     evaluate: bool = False
#     expected_keywords: list[str] = []












# @router.post("")
# def ask_question(payload: AskRequest):
#     if not payload.question.strip():
#         raise HTTPException(status_code=400, detail="Question is required.")
    
#     if payload.evaluate:
#         result = get_pipeline().answer_with_eval(
#             question=payload.question,
#             history=history,
#             use_hyde=payload.use_hyde,
#             # expected_keywords=payload.expected_keywords,
#         )

#         return {
#                 "answer": result["answer"],
#                 "sources": result["sources"][:4],
#                 "token_info": result.get("token_info", ""),
#                 "hypothetical_doc": result.get("hypothetical_doc"),
#                 "evaluation": result.get("evaluation"),
#                 "mode": result.get("mode"),
#             }

#     accumulated = ""
#     final_sources = []
#     token_info = ""
#     hypothetical_doc = None
#     status = ""

#     try:
#         history = [m.model_dump() for m in payload.history]

#         for event in get_pipeline().answer_stream(
#             payload.question,
#             history=history,
#             use_hyde=payload.use_hyde,
#         ):
#             if event["type"] == "status":
#                 status = event["message"]

#             elif event["type"] == "token":
#                 accumulated += event["content"]

#             elif event["type"] == "done":
#                 final_sources = event.get("sources", [])
#                 token_info = event.get("token_info", "")
#                 hypothetical_doc = event.get("hypothetical_doc")

#         return {
#             "answer": accumulated,
#             "sources": final_sources[:4],
#             "token_info": token_info,
#             "hypothetical_doc": hypothetical_doc,
#             "status": status,
#             "mode": "HyDE" if payload.use_hyde else "Standard",
#         }

#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))




@router.post("")
def ask_question(payload: AskRequest):
    if not payload.question.strip():
        raise HTTPException(status_code=400, detail="Question is required.")

    try:
        history = [m.model_dump() for m in payload.history]

        if payload.evaluate:
            result = get_pipeline().answer_with_eval(
                question=payload.question,
                history=history,
                use_hyde=payload.use_hyde,
                expected_keywords=payload.expected_keywords
            )

            return {
                "answer": result["answer"],
                "sources": result["sources"][:10],
                "token_info": result.get("token_info", ""),
                "hypothetical_doc": result.get("hypothetical_doc"),
                "evaluation": result.get("evaluation"),
                "mode": result.get("mode"),
                
            }

        accumulated = ""
        final_sources = []
        token_info = ""
        hypothetical_doc = None
        status = ""

        for event in get_pipeline().answer_stream(
            payload.question,
            history=history,
            use_hyde=payload.use_hyde,
        ):
            if event["type"] == "status":
                status = event["message"]

            elif event["type"] == "token":
                accumulated += event["content"]

            elif event["type"] == "done":
                final_sources = event.get("sources", [])
                token_info = event.get("token_info", "")
                hypothetical_doc = event.get("hypothetical_doc")

        return {
            "answer": accumulated,
            "sources": final_sources[:10],
            "token_info": token_info,
            "hypothetical_doc": hypothetical_doc,
            "status": status,
            "mode": "HyDE" if payload.use_hyde else "Standard",
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))