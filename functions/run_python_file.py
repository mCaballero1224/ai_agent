import os
import sys
import subprocess

from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", abs_file_path]

        if args:
            command.extend(args)
        sub_proc = subprocess.run(
            command,
            cwd=abs_working_dir,
            capture_output=True,
            text=True, timeout=30)
        output = []
        if sub_proc.returncode != 0:
            output.append(f"Proess exited with code {sub_proc.returncode}")
        if not sub_proc.stdout and not sub_proc.stderr:
            output.append("No output produced")
        else:
            output.append(f"STDOUT: {sub_proc.stdout}")
            output.append(f"STDERR: {sub_proc.stderr}")
        return "\n".join(output)
    except Exception as e:
        return f'Error executing Python file: {e}'

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "workding_directory": types.Schema(
                type=types.Type.STRING,
                description="Working directory of the Python file",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments for the Python file",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
    ),
)
