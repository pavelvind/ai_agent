import os
from google.genai import types
def get_files_info(working_directory, directory=None):
    abs_working_dir = os.path.abspath(working_directory)
    
    
    if directory is None:
        directory = "."
    
    target_dir = os.path.abspath(os.path.join(abs_working_dir, directory))

    # Security check: Ensure target_dir is within abs_working_dir
    if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(target_dir):
        return f"Error: {directory} is not a directory"
    
    # list files of directory
    contents = os.listdir(target_dir)
    final_response = ""
    
    # get_info
    for item in contents:
        item_path = os.path.join(target_dir, item)
        file_size = os.path.getsize(item_path)
        is_dir = os.path.isdir(item_path)
        final_response += f"- {item}: file_size={file_size} bytes is_dir={is_dir}\n"
    return final_response

# basically SDK from google telling how the fucntions should be called
# giving the llm the ability to respond in a good way
# our agent calls the fucnnion 
# deciding what to call
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info", # when you want to use this tool ask for it by the name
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