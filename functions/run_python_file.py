import os 
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str: 
  try : 
    working_directory_full = os.path.abspath(working_directory)
    full_path = os.path.normpath(os.path.join(working_directory_full , file_path))
    comm = os.path.commonpath([working_directory_full ,full_path ]) == working_directory_full
    if not comm : 
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_path) : 
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not full_path.endswith(".py") : 
        return f'Error: "{file_path}" is not a Python file'
    command = ["python" , full_path]
    if args : 
       command.extend(args)
    x = subprocess.run(command , 
        cwd = working_directory_full,
        capture_output=True,
        text=True,
        timeout=30
    )
    val = x.returncode
    s = ""
    stout = x.stdout
    ster = x.stderr
    if val != 0 : 
     s+=  f"Process exited with code {x.returncode}" 

    if not len(stout) and not len(ster) : 
       s+= "No output produced"
    
    if stout : 
       s += f"STDOUT:\n{x.stdout}\n"
    if x.stderr : 
       s += f"STDERR:\n{x.stderr}"
    return s 
  except Exception as e : 
     return f"Error: executing Python file: {e}"
schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python file relative to the working directory and optionally passes command-line arguments.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file relative to the working directory"
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    },
                    "description": "Optional command-line arguments passed to the Python file"
                }
            },
            "required": ["file_path"]
        }
    }
}
   