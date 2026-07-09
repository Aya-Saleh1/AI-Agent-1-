import os 
def write_file(working_directory: str, file_path: str, content: str) -> str:
  try : 
    working_directory_full = os.path.abspath(working_directory)
    full_path = os.path.normpath(os.path.join(working_directory_full , file_path))
    comm = os.path.commonpath([working_directory_full , full_path]) == working_directory_full
    if not comm : 
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(full_path) : 
        return f'Error: Cannot write to "{file_path}" as it is a directory' 
    name = os.path.dirname(full_path)    
    os.makedirs(name , exist_ok = True)
    with open(full_path , "w") as f :
        f.write(content)
  except Exception as e : 
     return f"Error: {e}"
     
  return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write on a file in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
           "properties": {
    "file_path": {
        "type": "string",
        "description": "File to write"
    },
    "content": {
        "type": "string",
        "description": "Text to write into the file"
    }
},
"required": [
    "file_path",
    "content"
]
        },
    },
}
   