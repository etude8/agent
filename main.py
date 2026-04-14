import os
import argparse
from dotenv import load_dotenv
from google import genai
from prompts import system_prompt
from google.genai import types
from functions.call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("Error, could not load api key")


def main():
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument(
        "--verbose", action="store_true", help="Enable verbose output"
    )
    args = parser.parse_args()

    messages = [
        types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
    ]
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )
    if not response.usage_metadata:
        raise RuntimeError("API request failure: no usage metadata returned")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(
            f"Response tokens: {response.usage_metadata.candidates_token_count}"
        )

    function_results = []
    if response.function_calls:
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, args.verbose)
            if not function_call_result.parts:
                raise Exception("Error: function_call_result.parts is empty")
            function_response = function_call_result.parts[0].function_response
            if function_response is None:
                raise Exception(
                    "Error: function_call_result.parts[0].function_response is None"
                )
            res = function_response.response
            if res is None:
                raise Exception(
                    "Error: function_call_result.parts[0].function_response.response is None"
                )
            function_results.append(res)
            if args.verbose:
                print(
                    f"-> {function_call_result.parts[0].function_response.response}"
                )

    else:
        print(response.text)


if __name__ == "__main__":
    main()
