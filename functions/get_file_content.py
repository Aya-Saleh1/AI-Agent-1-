import os 
def get_file_content(working_directory: str, file_path: str) -> str:
   try : 
     working_dir_full = os.path.abspath(working_directory)
     full_path = os.path.normpath(os.path.join(working_dir_full , file_path))
     comm = os.path.commonpath([working_dir_full , full_path]) == working_dir_full
     if not comm : 
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
     if not os.path.isfile(full_path) : 
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
     with open(full_path , "r") as f : 
        content = f.read(10000)
        if f.read(1):
          content += f'[...File "{file_path}" truncated at {1000} characters]'
        
        return content 
   except Exception as e : 
       return  f"Error: {e}"
       
schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "get the content of the files in a specified directory relative to the working directory",
        "parameters": {
            "type": "object",
           "properties": {
    "file_path": {
        "type": "string",
        "description": "Path to the file relative to the working directory"
    }
},
"required": ["file_path"]
        },
    },
}
   