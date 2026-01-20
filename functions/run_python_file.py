import os
import argparse
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))

    if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(abs_file_path) or not abs_file_path.endswith('.py'):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    command = ['python', abs_file_path]
    if args:
        command.extend(args)

    try:
        output = subprocess.run(command, timeout=30, capture_output=True, text=True)
        return f"STDOUT: {output.stdout}\nSTDERR: {output.stderr}"
    except Exception as e:
        return f"Error executing file: {e}"

# basically SDK from google telling how the fucntions should be called
# giving the llm the ability to respond in a good way
# our agent calls the fucnnion 
# deciding what to call
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python script located at the specified path within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="List of command-line arguments to pass to the script",
            ),
        },
        required=["file_path"],
    ),
)