from subprocess import run
import os

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file at a file_path relative to the working directory, with optional args to included on execution",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional args to be appended to file run command",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
        required=["file_path"],
    ),
)


def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file = (
            os.path.commonpath([working_dir_abs, target_file])
            == working_dir_abs
        )
        if not valid_target_file:
            raise Exception(
                f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
            )

        if not os.path.isfile(target_file):
            raise Exception(
                f'Error: "{file_path}" does not exist or is not a regular file'
            )

        if file_path[-3:] != ".py":
            raise Exception(f'Error: "{file_path}" is not a Python file')

        command = ["python", target_file]
        if args:
            command.extend(args)
        completed_process = run(
            command, capture_output=True, text=True, timeout=30
        )

        output = ""
        rc = completed_process.returncode
        if rc != 0:
            output += f"Process exited with code {rc}\n"
        if completed_process.stdout:
            output += f"STDOUT: {completed_process.stdout}\n"
        if completed_process.stderr:
            output += f"STDERR: {completed_process.stderr}\n"
        if not completed_process.stdout and not completed_process.stderr:
            output += "No output produced\n"
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"
