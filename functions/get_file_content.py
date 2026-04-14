import os
from google.genai import types
from constants import MAX_FILE_READ_SIZE

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads from a file_path relative to the working directory, reading and returning up to constants.MAX_FILE_READ_SIZE characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read content from, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)


def get_file_content(working_directory, file_path) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file = (
            os.path.commonpath([working_dir_abs, target_file])
            == working_dir_abs
        )
        if not valid_target_file:
            raise Exception(
                f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
            )

        if not os.path.isfile(target_file):
            raise Exception(
                f'Error: File not found or is not a regular file: "{target_file}"'
            )

        with open(target_file, "r") as f:
            file_content = f.read(MAX_FILE_READ_SIZE)
            if f.read(1):
                file_content += f'[...File "{file_path}" truncated at {MAX_FILE_READ_SIZE} characters]'
        return file_content

    except Exception as e:
        return f"Error: reading file: {e}"
