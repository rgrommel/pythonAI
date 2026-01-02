import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),},
    ),
)


def write_file(working_directory, file_path, content):
    try:
        full_file_path = os.path.normpath(os.path.join(working_directory, file_path))
        absolute_path = os.path.abspath(full_file_path)
        absolute_directory = os.path.abspath(working_directory)
        valid_target_dir = os.path.commonpath([absolute_directory, absolute_path]) == absolute_directory
        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(absolute_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        # Ensure the directory exists
        os.makedirs(os.path.dirname(absolute_path), exist_ok=True)

        with open(absolute_path, 'w') as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {str(e)}"