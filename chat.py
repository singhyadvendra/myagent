import os
import sys
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.environ.get("OPENAI_API_KEY")

if not api_key:
    print("Error: OPENAI_API_KEY not found in environment variables")
    sys.exit(1)

client = OpenAI(api_key=api_key)

if len(sys.argv) < 2:
    print("Usage: python script.py <your prompt here>")
    sys.exit(1)

verbose = '--verbose' in sys.argv
args = [arg for arg in sys.argv[1:] if arg != '--verbose']
prompt = " ".join(args)

# OpenAI API call
resp = client.chat.completions.create(
    model="gpt-4o-mini",  # or "gpt-4o", "gpt-3.5-turbo"
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print(resp.choices[0].message.content)

if verbose:
    print(f"User prompt: {prompt}")
    print(f"Prompt tokens: {resp.usage.prompt_tokens}")
    print(f"Response tokens: {resp.usage.completion_tokens}")