import os 
def get_files_info(working_directory: str, directory: str = ".") -> str:
    working_directory_d = os.path.abspath(working_directory)
    full_path = os.path.normpath(os.path.join(working_directory_d , directory))
    comm = os.path.commonpath([full_path , working_directory_d] ) == working_directory_d 
    if not comm : 
       return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    elif not os.path.isdir(full_path) : 
       return f'Error: "{directory}" is not a directory'
    else :
       s = os.listdir(full_path)
       ans = "" 

       for i in s : 
        try : 
          name = i 
          f_path = os.path.join(full_path , i)
          sz = os.path.getsize(f_path)
          is_dir = os.path.isdir(f_path)
          st = f"- {name}: file_size={sz} bytes, is_dir={is_dir}"
          ans += st 
          ans += '\n'
        except Exception as e :
           return f"Error : {e}" 

       return ans 

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
     
