 
# from fastapi import APIRouter

# router = APIRouter(prefix="/stats", tags=["Stats"])


# @router.get("")
# def get_stats():

#     return {
#         "total_chunks": 100,
#         "unique_sources": 4,
#         "sources": [
#             "labor.txt",
#             "history.pdf",
#         ],
#     }



from fastapi import APIRouter, HTTPException

from app.services.rag_pipeline import get_pipeline

router = APIRouter(prefix="/stats", tags=["Stats"])


@router.get("")
def get_stats():
    try:
        stats = get_pipeline().get_stats()

        return {
            "total_chunks": stats.get("total_chunks", 0),
            "unique_sources": stats.get("unique_sources", 0),
            "sources": stats.get("sources", []),
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/clear")
def clear_database():
    try:
        get_pipeline().clear()

        return {
            "message": "Database cleared successfully."
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))    