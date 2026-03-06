import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if valid_target_dir:
            if os.path.isfile(target_dir):
                if ".py" in target_dir:
                    command = ["python", target_dir]
                    if args != None:
                        command.extend(args)
                    subproc = subprocess.run(command, capture_output=True, timeout=30, text=True)
                    output_string = []
                    if subproc.returncode != 0:
                        output_string.append(f"Process exited with code {subproc.returncode}")
                    if subproc.stdout != None:
                        output_string.append(f"STDOUT: {subproc.stdout}")
                    else:
                        output_string.append(f"No output produced")
                    if subproc.stderr != None:
                        output_string.append(f"STDERR: {subproc.stderr}")
                    else:
                        output_string.append(f"No output produced")
                    return "\n".join(output_string)
                else:
                    return f'Error: "{file_path}" is not a Python file'
            else:
                return f'Error: "{file_path}" does not exist or is not a regular file'
        else:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    except Exception as e:
        return f'Error: executing Python file: {e}'

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="run a python script and add arguments if needed",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path for the py file which should be executed",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional arguments for the script default is None",
            ),
        },
        required=["file_path"],
    ),
)
