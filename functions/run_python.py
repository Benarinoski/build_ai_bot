import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.join(working_directory, file_path)
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        # print("not allowed")
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(full_path):
        # print("not dir")
        return f'Error: File "{file_path}" not found.'
    # print(".".split(file_path))
    if ".py" not in file_path[-3:]:
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        completed = subprocess.run(["uv", "run", file_path, *args], cwd=working_directory, capture_output=True, timeout=30.0, text=True)
        if completed.returncode != 0:
            return f"STDOUT: {completed.stdout} \nSTDERR: {completed.stderr} \nProcess exited with code {completed.returncode}"
        if completed.stdout == None:
            return f"No output produced"
        return f"STDOUT: {completed.stdout} \nSTDERR: {completed.stderr}"
    except Exception as e:
        return f"Error: executing Python file: {e}"