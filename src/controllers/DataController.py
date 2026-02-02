import os
from .BaseController import BaseController
from fastapi import  UploadFile
from models import ResponseSignal
from .ProjectController import ProjectController
import re
class DataController(BaseController):
    

    def __init__(self):
        super().__init__()

        self.size_scale = 1024 * 1024  # Convert MB to Bytes


    def validate_uploaded_file(self, file: UploadFile):
        # Implement file validation logic here
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False, ResponseSignal.INVALID_FILE_TYPE.value

        if file.size > self.app_settings.FILE_MAX_SIZE * self.size_scale:
            return False, ResponseSignal.FILE_TOO_LARGE.value

        return True, ResponseSignal.FILE_UPLOAD_SUCCESS.value
    

    def generate_unique_filename(self, original_filename: str , project_id:str):
        random_key = self.generate_random_string()
        project_path = ProjectController().get_project_path(project_id=project_id)

        cleaned_filename = self.getclean_file_name(original_filename=original_filename)
        new_file_path = os.path.join(project_path, random_key + "_" + cleaned_filename)
        while os.path.exists(new_file_path):
            random_key = self.generate_random_string()
            new_file_path = os.path.join(project_path, random_key + "_" + cleaned_filename)

        return new_file_path ,  random_key + "_" + cleaned_filename
    
    def getclean_file_name(self, original_filename: str):
        cleaned_filename = re.sub(r'[^\w.]', '', original_filename.strip())
        cleaned_filename = cleaned_filename.replace(' ', '_')

        return cleaned_filename