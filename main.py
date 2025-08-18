import sys
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get('GEMINI_API_KEY')

client = genai.Client(api_key=api_key)

user_prompt = sys.argv[1]
messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]

def main():
    if len(user_prompt) < 1:
        print("Error: No prompt provided \nUsage: main.py <prompt>")
        sys.exit(1)
    
    print("Hello from build-ai-bot! \n")

    response = client.models.generate_content(model='gemini-2.0-flash-001', contents=messages)
    y = response.usage_metadata.candidates_token_count
    x = response.usage_metadata.prompt_token_count

    if "--verbose" in sys.argv:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {x} \nResponse tokens: {y} \n")

    print(response.text)


if __name__ == "__main__":
    main()
