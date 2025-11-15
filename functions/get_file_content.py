import os
from config import MAX_FILE_CHARS


def get_file_content(working_directory, file_path):
    """
    Reads and returns the content of a file within the working directory.

    Args:
        working_directory: The base working directory
        file_path: Relative path to the file within working_directory

    Returns:
        String with file content or error message
    """
    # Create the full path
    full_path = os.path.join(working_directory, file_path)

    # Get absolute paths for security check
    abs_working_dir = os.path.abspath(working_directory)
    abs_full_path = os.path.abspath(full_path)

    # Check if the path is within working directory boundaries
    if not abs_full_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    # Check if the path exists and is a file
    if not os.path.isfile(abs_full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    # Read the file content
    try:
        with open(abs_full_path, "r") as f:
            file_content = f.read(MAX_FILE_CHARS + 1)  # Read one extra char to check if truncation needed

        # Check if truncation is needed
        if len(file_content) > MAX_FILE_CHARS:
            file_content = file_content[:MAX_FILE_CHARS]
            file_content += f'\n[...File "{file_path}" truncated at {MAX_FILE_CHARS} characters]'

        return file_content

    except PermissionError:
        return f'Error: Permission denied to read "{file_path}"'
    except UnicodeDecodeError:
        return f'Error: Cannot decode "{file_path}" as text'
    except Exception as e:
        return f'Error: {str(e)}'