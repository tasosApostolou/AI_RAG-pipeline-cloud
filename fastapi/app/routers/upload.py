 
# # from fastapi.app import APIRouter, UploadFile, File
# from fastapi import APIRouter, UploadFile,File

# from pathlib import Path

# router = APIRouter(prefix="/upload", tags=["Upload"])

# UPLOAD_DIR = Path("uploaded_docs")
# UPLOAD_DIR.mkdir(exist_ok=True)


# @router.post("")
# async def upload_document(file: UploadFile = File(...)):

#     save_path = UPLOAD_DIR / file.filename

#     with open(save_path, "wb") as f:
#         content = await file.read()
#         f.write(content)

#     return {
#         "filename": file.filename,
#         "chunks": 5,
#     }

from pathlib import Path
from tempfile import NamedTemporaryFile

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.rag_pipeline import get_pipeline

router = APIRouter(prefix="/upload", tags=["Upload"])


@router.post("")
async def upload_document(file: UploadFile = File(...)):
    try:
        suffix = Path(file.filename).suffix

        with NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name

        chunks = get_pipeline().ingest(
            file_path=tmp_path,
            original_filename=file.filename,
            )

        return {
            "filename": file.filename,
            "chunks": chunks,
            "message": f"✅ {file.filename} → {chunks} chunks added",
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))