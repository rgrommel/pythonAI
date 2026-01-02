import os
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to read files from, relative to the working directory (default is the working directory itself)",
            ),
            "file": types.Schema(
                type=types.Type.STRING,
                description="File path to read from, relative to the working directory",
            ),
        },
    ),
)

def get_file_content(working_directory, file):
    try:
        file_path = os.path.normpath(os.path.join(working_directory, file))
        absolute_path = os.path.abspath(file_path)
        absolute_directory = os.path.abspath(working_directory)
        valid_target_dir = os.path.commonpath([absolute_directory, absolute_path]) == absolute_directory
        if not valid_target_dir:
            return f'Error: Cannot read "{file}" as it is outside the permitted working directory'
        if not os.path.isfile(file_path):
            return f'Error: File not found or is not a regular file: "{file}"'
        with open(absolute_path) as file:
            content = file.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if file.read(1):
                content += f'[...File "{file}" truncated at {MAX_CHARS} characters]'
        return content
    
    except Exception as e:
        return f"Error: {str(e)}"