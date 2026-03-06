import os
from dotenv import load_dotenv
from google.genai import types

load_dotenv()
max_chars = int(os.environ.get("MAX_CHARS"))

def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if valid_target_dir:
            if os.path.isfile(target_dir):
                with open(target_dir, "r") as f:
                    file_content = f.read(max_chars)
                    if f.read(max_chars + 1) != "":
                        file_content += f'[...File "{file_path}" truncated at {max_chars} characters]'
                    return file_content
            else:
                return f'Error: File not found or is not a regular file: "{file_path}"'
        else:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    except Exception as e:
        return f'Error: {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="get the content of a file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path from which the content should get collected",
            ),
        },
    ),
)
