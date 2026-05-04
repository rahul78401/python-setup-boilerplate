import os
import zipfile
import shutil
import uuid

MAX_DEPTH = 5
ALLOWED_EXTENSIONS = None 


def is_zip(file_path: str) -> bool:
    return zipfile.is_zipfile(file_path)


def safe_filename(filename: str) -> str:
    # avoid overwrite by adding unique suffix
    name, ext = os.path.splitext(filename)
    return f"{name}_{uuid.uuid4().hex[:6]}{ext}"


def extract_zip(file_path: str, extract_to: str):
    with zipfile.ZipFile(file_path, 'r') as zip_ref:
        zip_ref.extractall(extract_to)


def flatten_and_collect(root_dir: str):
    all_files = []

    for root, _, files in os.walk(root_dir):
        for file in files:
            full_path = os.path.join(root, file)
            all_files.append(full_path)

    return all_files


def process_nested_zips(base_dir: str, depth=0):
    if depth > MAX_DEPTH:
        return

    for root, _, files in os.walk(base_dir):
        for file in files:
            file_path = os.path.join(root, file)

            if is_zip(file_path):
                temp_extract_dir = os.path.join(
                    base_dir, f"_extract_{uuid.uuid4().hex[:6]}"
                )
                os.makedirs(temp_extract_dir, exist_ok=True)

                try:
                    extract_zip(file_path, temp_extract_dir)
                except Exception:
                    continue  # skip bad zip

                # remove zip after extraction (optional)
                os.remove(file_path)

                # move extracted files to base_dir (flatten)
                for sub_root, _, sub_files in os.walk(temp_extract_dir):
                    for sub_file in sub_files:
                        src = os.path.join(sub_root, sub_file)
                        dst = os.path.join(base_dir, safe_filename(sub_file))
                        shutil.move(src, dst)

                shutil.rmtree(temp_extract_dir, ignore_errors=True)

                # recursive call for nested zips
                process_nested_zips(base_dir, depth + 1)


def extract_all(file_path: str, output_dir: str):
    os.makedirs(output_dir, exist_ok=True)

    # Step 1: If zip → extract
    if is_zip(file_path):
        extract_zip(file_path, output_dir)
    else:
        # just copy file into output_dir
        dst = os.path.join(output_dir, safe_filename(os.path.basename(file_path)))
        shutil.copy(file_path, dst)

    # Step 2: Handle nested zips
    process_nested_zips(output_dir)

    # Step 3: Collect all final files
    files = flatten_and_collect(output_dir)

    return files