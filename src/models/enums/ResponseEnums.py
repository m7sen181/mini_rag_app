from enum import Enum

class ResponseSignal(Enum):



    FILE_UPLOAD_CANCELLED = "file upload cancelled"
    FILE_UPLOAD_IN_PROGRESS = "file upload in progress" 

    FILE_UPLOAD_SUCCESS = "file upload success"
    FILE_UPLOAD_FAILED = "file upload failed"
    INVALID_FILE_TYPE = "Invalid File Type"
    FILE_TOO_LARGE = "File Too Large"
    
    FILE_PROCESSING_SUCCESS = "file processing success" 
    FILE_PROCESSING_FAILED = "file processing failed"