import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if valid_target_dir:
            if not os.path.isdir(target_dir):
                os.makedirs(os.path.dirname(target_dir), exist_ok=True)
                with open(target_dir, "w") as f:
                    written = f.write(content)
                    return f'Successfully wrote to "{file_path}" ({written} characters written)'
            else:
                return f'Error: Cannot write to "{file_path}" as it is a directory'
        else:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    except Exception as e:
        return f'Error: {e}'
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="write and replace content to a file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of file which should be written",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content for the file",
            ),
        },
        required=["file_path","content"],
    ),
)
