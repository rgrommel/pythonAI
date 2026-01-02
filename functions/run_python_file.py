import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute a Python file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to read files from, relative to the working directory (default is the working directory itself)",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list of arguments to pass to the Python file",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        full_file_path = os.path.normpath(os.path.join(working_directory, file_path))
        absolute_path = os.path.abspath(full_file_path)
        absolute_directory = os.path.abspath(working_directory)
        valid_target_dir = os.path.commonpath([absolute_directory, absolute_path]) == absolute_directory
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(absolute_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if os.path.splitext(file_path)[1] != '.py':
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", absolute_path]
        if(args != None):
            command.extend(args)

        process = subprocess.run(command, capture_output=True, text=True, cwd=absolute_directory, timeout=30)
        message = ""
        if process.returncode != 0:
            message += f"Process exited with code {process.returncode}\n"
        if process.stdout == None and process.stderr == None:
            message += f"No output produced"
        else:
            if process.stdout:
                message += f"STDOUT:\n{process.stdout}\n"
            if process.stderr:
                message += f"STDERR:\n{process.stderr}\n"
        return message


    except Exception as e:
        return f"Error: executing Python file: {e}"