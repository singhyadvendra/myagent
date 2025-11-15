import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    """Lists files and directories with their information."""
    full_path = os.path.join(working_directory, directory)
    abs_working_dir = os.path.abspath(working_directory)
    abs_full_path = os.path.abspath(full_path)

    if not abs_full_path.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.exists(abs_full_path):
        return f'Error: "{directory}" is not a directory'

    if not os.path.isdir(abs_full_path):
        return f'Error: "{directory}" is not a directory'

    result_lines = []

    try:
        entries = os.listdir(abs_full_path)
        entries.sort()

        for entry in entries:
            entry_path = os.path.join(abs_full_path, entry)
            file_size = os.path.getsize(entry_path)
            is_dir = os.path.isdir(entry_path)
            result_lines.append(f"- {entry}: file_size={file_size} bytes, is_dir={is_dir}")

        return "\n".join(result_lines)

    except PermissionError:
        return f'Error: Permission denied to access "{directory}"'
    except Exception as e:
        return f'Error: {str(e)}'


# Schema declarations
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files and directories in a given directory path",
    parameters={
        "type": "object",
        "properties": {
            "directory": {
                "type": "string",
                "description": "The relative path to the directory to list (default: '.')"
            }
        },
        "required": []
    }
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the content of a file",
    parameters={
        "type": "object",
        "properties": {
            "file_path": {
                "type": "string",
                "description": "The relative path to the file to read"
            }
        },
        "required": ["file_path"]
    }
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file with optional command-line arguments",
    parameters={
        "type": "object",
        "properties": {
            "file_path": {
                "type": "string",
                "description": "The relative path to the Python file to execute"
            },
            "args": {
                "type": "array",
                "items": {"type": "string"},
                "description": "Optional list of command-line arguments to pass to the script"
            }
        },
        "required": ["file_path"]
    }
)

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites content to a file",
    parameters={
        "type": "object",
        "properties": {
            "file_path": {
                "type": "string",
                "description": "The relative path to the file to write"
            },
            "content": {
                "type": "string",
                "description": "The content to write to the file"
            }
        },
        "required": ["file_path", "content"]
    }
)

# Available functions list
# Available functions list - wrap in Tool
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)