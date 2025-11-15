import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import (
    schema_get_files_info,
    schema_get_file_content,
    schema_run_python_file,
    schema_write_file,
)
from functions.call_function import call_function

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

if len(sys.argv) < 2:
    print("Usage: python script.py <your prompt here>")
    sys.exit(1)

verbose = '--verbose' in sys.argv
args = [arg for arg in sys.argv[1:] if arg != '--verbose']
prompt = " ".join(args)

system_prompt = """
You are a helpful AI coding agent that can read, write, and execute Python code.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.

When debugging code:
1. First, run the code to reproduce the issue
2. Read relevant files to understand the implementation
3. Identify the bug
4. Write the corrected code
5. Run the code again to verify the fix worked

When you have completed the task or gathered enough information to answer the user's question, provide a clear and concise final response without making additional function calls.
"""

# Create tool with function declarations
tools = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)

# Initialize conversation with user's prompt
messages = [
    types.Content(role="user", parts=[types.Part(text=prompt)]),
]

# Agent loop - max 20 iterations
max_iterations = 20

for iteration in range(max_iterations):
    try:
        # Call the API with current conversation history
        resp = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[tools],
                system_instruction=system_prompt
            ),
        )

        # Add all candidate responses to messages
        for candidate in resp.candidates:
            messages.append(candidate.content)

        # Check if model wants to call functions
        has_function_calls = False
        function_responses = []

        for candidate in resp.candidates:
            for part in candidate.content.parts:
                if hasattr(part, 'function_call') and part.function_call:
                    has_function_calls = True

                    # Call the function
                    function_call_result = call_function(part.function_call, verbose=verbose)

                    # Verify the result has expected structure
                    if not function_call_result.parts or not hasattr(function_call_result.parts[0],
                                                                     'function_response'):
                        raise Exception("Function call did not return expected response structure")

                    # Print the result if verbose
                    if verbose:
                        print(f"-> {function_call_result.parts[0].function_response.response}")

                    # Collect function response
                    function_responses.append(function_call_result.parts[0])

        # If there were function calls, add their responses to messages
        if function_responses:
            messages.append(types.Content(role="user", parts=function_responses))
            continue  # Continue the loop to process function results

        # Check if model is finished (no function calls and has text response)
        if not has_function_calls and resp.text:
            print("Final response:")
            print(resp.text)
            break

        # If we got here with no function calls and no text, something's wrong
        if not has_function_calls and not resp.text:
            print("Error: Model response contains neither function calls nor text")
            break

    except Exception as e:
        print(f"Error during agent loop: {e}")
        break

# Print verbose info at the end
if verbose:
    print(f"\nUser prompt: {prompt}")
    print(f"Total iterations: {iteration + 1}")