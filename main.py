import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

# load environment variables
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

# setup argparser
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
# parse arguments
args = parser.parse_args()

# list of messages to store the conversation
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

if api_key is None:
    raise RuntimeError("Gemini API key not found")

client = genai.Client(api_key=api_key)

def main():
    # get ai model response
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages
    )

    # handle error getting response or metadata
    if response.usage_metadata is None:
        raise RuntimeError("request failed; no usage metadata returned")

    if args.verbose:
        prompt_token_count = response.usage_metadata.prompt_token_count
        response_token_count = response.usage_metadata.candidates_token_count
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {prompt_token_count}")
        print(f"Response tokens: {response_token_count}")
    print(response.text)


if __name__ == "__main__":
    main()
