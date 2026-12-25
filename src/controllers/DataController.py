from .BaseController import BaseController 
from .ProjectController import ProjectController
from fastapi import UploadFile 
from models import ResponseSignal
import os 
import re 


class DataController(BaseController):
    def __init__(self):
        super().__init__()
        self.size_scale = 1048576 #convert MB to bytes

    def validate_uploaded_file(self, file:UploadFile):
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False, ResponseSignal.FILE_TYPE_NOT_SUPPORTED.value
        if file.size > self.app_settings.FILE_MAX_SIZE * self.size_scale:
            return False, ResponseSignal.FILE_SIZE_EXCEEDED.value
        return True, ResponseSignal.FILE_UPLOADE_SUCCESS.value

    def generate_unique_filepath(self, origin_filename:str, project_id:str):

        random_filename = self.generate_random_string()
        cleaned_filename = self.clean_filename(origin_filename=origin_filename)
        project_path_dir = ProjectController().get_project_path(project_id=project_id)
        random_key = self.generate_random_string()

        new_file_path = os.path.join(
            project_path_dir, 
            random_filename + "_" + cleaned_filename
            )
        
        while os.path.exists(new_file_path):
            random_key = self.generate_random_string()
            new_file_path = os.path.join(
            project_path_dir, 
            random_key + "_" + cleaned_filename
            )

        return new_file_path,  random_key + "_" + cleaned_filename


    def clean_filename(self, origin_filename:str):
        cleaned_filename = re.sub(r'[^\w.]', '', origin_filename.strip())
        return cleaned_filename

