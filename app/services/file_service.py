import os
import shutil
from fastapi import UploadFile

def save_uploaded_file(file: UploadFile, directory: str) -> str:
    """
    Saves an uploaded file to the designated directory.
    Returns the absolute path of the saved file.
    """
    os.makedirs(directory, exist_ok=True)
    file_path = os.path.join(directory, file.filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    return os.path.abspath(file_path)
