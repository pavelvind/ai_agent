import os
from google.genai import types
def write_file(working_directory, file_path, content):
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(abs_working_directory, file_path))

    if os.path.commonpath([abs_working_directory, abs_file_path]) != abs_working_directory:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(abs_file_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    # make sure parent dir exist (exist the dirs for non exisitng file)
    parent_dir = os.path.dirname(abs_file_path)
    try:
        os.makedirs(parent_dir, exist_ok=True)
    except Exception as e:
        return f"couldnt create parent dirs {parent_dir} = {e}"

    with open(abs_file_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    return f'Successfully wrote to "xz{file_path}" ({len(content)} characters written)'

# basically SDK from google telling how the fucntions should be called
# giving the llm the ability to respond in a good way
# our agent calls the fucnnion 
# deciding what to call
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file at the specified path. If the file exists, it will be overwritten.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)