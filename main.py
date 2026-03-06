import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function


def call_llm(messages, api_key):
    client = genai.Client(api_key=api_key)
    ai_request = client.models.generate_content(model="gemini-2.5-flash",contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0))
    return ai_request

def get_api_key():
    load_dotenv()
    return os.environ.get("GEMINI_API_KEY")

def build_message(args):
    messages = [types.Content(role="user",parts=[types.Part(text=args.promt)])]
    return messages

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    parser.add_argument("promt", type=str, help="Enter your Promt")
    args = parser.parse_args()
    api_key = get_api_key()
    response = None
    if api_key == None:
        raise RuntimeError("Check your .env file if exits and entry GEMINI_API_KEY is given.")
    messages = build_message(args)
    for _ in range(20):
        request = call_llm(messages, api_key)
        if request.candidates != None:
            for candidate in request.candidates:
                messages.append(candidate.content)
        usage_metadata = request.usage_metadata
        if usage_metadata == None:
            raise RuntimeError("There are no metadata given from the request")
        if args.verbose:
            print(f"User prompt: {args.promt}")
            print(f"Prompt tokens: {usage_metadata.prompt_token_count}")
            print(f"Response tokens: {usage_metadata.candidates_token_count}")
        if request.function_calls != None:
            function_call_result_list = []
            for call in request.function_calls:
                function_call_result = call_function(call, args.verbose)
                if len(function_call_result.parts) > 0:
                    if function_call_result.parts[0].function_response != None:
                        if function_call_result.parts[0].function_response.response != None:
                            function_call_result_list.append(function_call_result.parts[0])
                            if args.verbose:
                                print(f"-> {function_call_result.parts[0].function_response.response}")
                        else:
                            raise Exception("function call result is empty")
                    else:
                        raise Exception("function call response is empty")
                else:
                    raise Exception("function call parts are empty")
        else:
            response = request.text
            break
        messages.append(types.Content(role="user", parts=function_call_result_list))

    if response != None:
        print(f"Response:\n{response}")
    else:
        print("Request reached the iteration limit")
        sys.exit(1)

main()





