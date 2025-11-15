import os
import subprocess


def run_python_file(working_directory, file_path, args=[]):
    """
    Executes a Python file within the working directory.

    Args:
        working_directory: The base working directory
        file_path: Relative path to the Python file within working_directory
        args: Optional list of command-line arguments to pass to the script

    Returns:
        String with execution output or error message
    """
    # Create the full path
    full_path = os.path.join(working_directory, file_path)

    # Get absolute paths for security check
    abs_working_dir = os.path.abspath(working_directory)
    abs_full_path = os.path.abspath(full_path)

    # Check if the path is within working directory boundaries
    if not abs_full_path.startswith(abs_working_dir + os.sep) and abs_full_path != abs_working_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    # Check if file exists
    if not os.path.exists(abs_full_path):
        return f'Error: File "{file_path}" not found.'

    # Check if file is a Python file
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        # Run the Python file
        result = subprocess.run(
            ['python', abs_full_path] + args,
            capture_output=True,
            text=True,
            timeout=30,
            cwd=abs_working_dir
        )

        # Build output string
        output_parts = []

        if result.stdout:
            output_parts.append(f"STDOUT:\n{result.stdout}")

        if result.stderr:
            output_parts.append(f"STDERR:\n{result.stderr}")

        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")

        if not output_parts:
            return "No output produced."

        return "\n".join(output_parts)

    except subprocess.TimeoutExpired:
        return "Error: executing Python file: Process timed out after 30 seconds"
    except Exception as e:
        return f"Error: executing Python file: {e}"