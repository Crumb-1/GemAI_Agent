import os
from dotenv import load_dotenv
from google import genai
import sys
from google.genai import types


# Load environment variables from .env file
load_dotenv()
# Init GenAI client with the API key from environment variables
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    # Check if a prompt is provided as an argument / exit if not
    if len(sys.argv) < 2:
        sys.exit(1)
    
    #Define the user prompt from command line argument and generate a response
    user_prompt = sys.argv[1]
    messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]
    response = client.models.generate_content(
    model="gemini-2.0-flash-001",
    contents=messages,
)
    # Print the response text and token usage if verbose flag is set
    if len (sys.argv) >2 and sys.argv[2] == "--verbose":
        print("User prompt:", user_prompt)
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)
        print(response.text)
    else:
        print(response.text)

if __name__ == "__main__":
    main()
