import os
from google.genai import types
def get_file_content(working_directory, file_path):
    # can't mix absolute and relative paths
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))
    
    # check if file path is part of working directory
    if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(abs_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    MAX_CHARS = 10000

    # read the file limit chars to 10k to save tokens
    try:
        with open(file_path, 'r') as f:
            file_content_string = f.read(MAX_CHARS)
        return file_content_string

    except Exception as e:
        return f"Error reading file: {e}"

# basically SDK from google telling how the fucntions should be called
# giving the llm the ability to respond in a good way
# our agent calls the fucnnion 
# deciding what to call
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the content of a specific file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)