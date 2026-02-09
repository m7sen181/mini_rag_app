from fastapi import FastAPI, APIRouter, Depends, UploadFile, status
from fastapi.responses import JSONResponse
import os
from helpers.config import get_settings, Settings
from controllers import DataController , ProjectController, ProcessController
import aiofiles
from models import ResponseSignal
import logging
from .schemes.data import ProcessRequest

logger = logging.getLogger("uvicorn.error")

data_router = APIRouter(
    prefix="/API/v1/data",
    tags=["api_v1","data"]
)

@data_router.post("/upload/{project_id}")
async def upload_data(project_id:str, file:UploadFile,
                        app_settings:Settings =Depends(get_settings)):
    

    data_controller = DataController()
    is_valid, result_Signal = data_controller.validate_uploaded_file(file=file)
    

    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"message": result_Signal}
        )
    project_dir_path = ProjectController().get_project_path(project_id=project_id)
    file_path, file_id = data_controller.generate_unique_filename(
        original_filename=file.filename,
        project_id=project_id
    )
    try: 
        async with aiofiles.open(file_path, "wb") as out_file:
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):
                await out_file.write(chunk)
    except Exception as e:

        logger.error(f"File upload failed: {e}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"message": ResponseSignal.FILE_UPLOAD_FAILED.value}
        )

    return JSONResponse(
        content={"message": ResponseSignal.FILE_UPLOAD_SUCCESS.value,
                 "file_id": file_id}
    )

@data_router.post("/process/{project_id}")
async def process_endpoint(project_id:str, process_request:ProcessRequest):
    file_id =  process_request.file_id
    chunk_size = process_request.chunk_size
    overlap_size = process_request.overlap_size
 
    proccess_controller = ProcessController(project_id=project_id)

    file_content = proccess_controller.get_file_content(file_id=file_id)

    file_chunks = proccess_controller.process_file_content(
        file_content=file_content,
        file_id=file_id,
        chunk_size=chunk_size,
        overlap_size=overlap_size
    )

    if file_chunks is None or len(file_chunks) == 0:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"signal": ResponseSignal.FILE_PROCESSING_FAILED.value}
        )

    return file_chunks



    # Save the uploaded file
    # file_path = os.path.join(app_settings.UPLOAD_DIR, file.filename)
    # with open(file_path, "wb") as buffer:
    #     content = await file.read()
    #     buffer.write(content)
    # return {"message": "File uploaded successfully"}