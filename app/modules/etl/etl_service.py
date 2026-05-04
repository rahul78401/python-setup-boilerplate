from .helper.file_extractor import *
import os

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)

def get_users():
    return ["Rahul", "Amit", "Suresh"]



async def process_file(file):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    output_dir = os.path.join(UPLOAD_DIR, f"extracted_{file.filename}")

    files = extract_all(file_path, output_dir)

    return {
        "saved_path": file_path,
        "extracted_files": files
    }