import os


def write_file(working_directory, file_path, content):
    """
    Writes content to a file within the working directory.

    Args:
        working_directory: The base working directory
        file_path: Relative path to the file within working_directory
        content: String content to write to the file

    Returns:
        Success message string with character count or error message string
    """
    # Create the full path
    full_path = os.path.join(working_directory, file_path)

    # Get absolute paths for security check
    abs_working_dir = os.path.abspath(working_directory)
    abs_full_path = os.path.abspath(full_path)

    # Check if the path is within working directory boundaries
    if not abs_full_path.startswith(abs_working_dir + os.sep) and abs_full_path != abs_working_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    # Get the directory path
    dir_path = os.path.dirname(abs_full_path)

    try:
        # Create parent directories if they don't exist
        if dir_path and not os.path.exists(dir_path):
            os.makedirs(dir_path, exist_ok=True)

        # Write content to file
        with open(abs_full_path, "w") as f:
            f.write(content)

        char_count = len(content)
        return f'{char_count} characters written'

    except PermissionError:
        return f'Error: Permission denied to write to "{file_path}"'
    except IsADirectoryError:
        return f'Error: "{file_path}" is a directory, not a file'
    except Exception as e:
        return f'Error: {str(e)}'