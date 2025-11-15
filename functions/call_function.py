from google.genai import types
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from functions.write_file import write_file


def call_function(function_call_part, verbose=False):
    """
    Handles calling one of the available functions based on the function call.

    Args:
        function_call_part: A types.FunctionCall with .name and .args
        verbose: Whether to print verbose output

    Returns:
        types.Content with the function response
    """
    function_name = function_call_part.name
    args = dict(function_call_part.args)

    # Print function call info
    if verbose:
        print(f"Calling function: {function_name}({args})")
    else:
        print(f" - Calling function: {function_name}")

    # Add working directory to args
    working_directory = "./calculator"
    args["working_directory"] = working_directory

    # Map of function names to actual functions
    available_functions = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file
    }

    # Check if function exists
    if function_name not in available_functions:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    # Call the function
    function = available_functions[function_name]
    function_result = function(**args)

    # Return the result
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )