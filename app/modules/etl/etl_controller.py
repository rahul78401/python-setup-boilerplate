from fastapi import APIRouter, UploadFile, File, HTTPException
from .etl_service import process_file

#swager stuff here 
router = APIRouter(prefix="/etl",tags=["ETL"])


@router.get("/test")
def get_users():
    return ["rahul is king"]


@router.post("/host-tender/upload", summary="Upload a file")
async def upload_file(file: UploadFile = File(...)):
    
    if not file:
        raise HTTPException(400, "File is required")

    # allowed_types = ["application/pdf", "image/png", "image/jpeg"]
    # if file.content_type not in allowed_types:
    #     raise HTTPException(400, "Unsupported file type")

    result = await process_file(file)

    return {
        "filename": file.filename,
        "status": "uploaded",
        "result": result
    }