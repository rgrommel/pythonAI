import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_directory_info(directory):
    dir_contents = os.listdir(directory)
    files_info = ""

    for content in dir_contents:
        content_path = os.path.join(directory, content)
        if os.path.isfile(content_path):
            file_size = os.path.getsize(content_path)
            files_info += f"- {content}: file_size={file_size} bytes, is_dir=False\n"
        elif os.path.isdir(content_path):
            file_size = os.path.getsize(content_path)
            files_info += f"- {content}: file_size={file_size} bytes, is_dir=True\n"
    return files_info

def get_files_info(working_directory, directory="."):
    abslute_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abslute_path, directory))
    valid_target_dir = os.path.commonpath([abslute_path, target_dir]) == abslute_path
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    try:
        dir_info = get_directory_info(target_dir)
        return dir_info
    
    except Exception as e:
        return f"Error: {str(e)}"