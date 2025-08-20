import os
import subprocess
from google import genai
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the python function from the chosen file path and returns the stdout, stderr, and return code if exit code is not 0. Constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file containing the python function to run, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
            "args": types.Schema(
                type=types.Type.OBJECT,
                description="An optional list of additional arguments to run through the desired python function. Okay if not provided.",
            ),
        },
    ),
)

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