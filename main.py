import os
from dotenv import load_dotenv
from google import genai
from google.genai import types # for context
from google.genai import errors
from call_function import available_functions
import argparse
import sys
from functions.get_files_info import get_files_info
from prompts import system_prompt

def main():
    load_dotenv()

    # safely retrieve gemini api
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY not found in environment.")
        sys.exit(1)

    # create new parser object
    parser = argparse.ArgumentParser(description='Chatbot')
    parser.add_argument('user_prompt', type=str, help='user_prompt')
    parser.add_argument('--verbose', action='store_true', help='Enable verbose output')
    args = parser.parse_args() # allows access to 'args.user_promp'

    # new instance of gemini client
    client = genai.Client(api_key=api_key)

    # used for context window -> generates a list of old mesages
    messages = [types.Content(role='user', parts=[types.Part(text=args.user_prompt)])]
    
    # api call
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
        )
    except errors.ClientError as e:
        print(f"API Error: {e}")
        return

    if response is None or response.usage_metadata is None:
        print("Response is malformed")
        return
    
    # Check for function calls
    function_calls = [part.function_call for part in response.candidates[0].content.parts if part.function_call]

    if function_calls:
        for function_call in function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(response.text)
        return

    if args.verbose:
        print(f"user prompt: {messages}")
        print(f"Prompt tokens (input): {response.usage_metadata.prompt_token_count}")
        print(f"Candidate tokens (output): {response.usage_metadata.candidates_token_count}")

    #print(get_files_info('calculator', 'pkg'))
if __name__ == "__main__":
    main()
