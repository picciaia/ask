# A simple python script to use OpenAI client to ask questions and get answers.

import httpx
from openai import OpenAI
import argparse
import Loader
#  import animation
from rich.console import Console
from rich.markdown import Markdown

# Set OpenAI's API key and API base to use vLLM's API server.

api_key = "6lmkTkJY89v2gZdyegq3IpsnoaliSzei"
api_base = "http://192.168.2.51:30001/v1"
model = "qwen3.8-27b"
system_prompt = "You are a helpful command line assistant. Responde with short and concise answers."
print_raw_response = False

# Replace default parameters with script parameters if provided.
parser = argparse.ArgumentParser(description="Ask questions to OpenAI API.")
parser.add_argument("--api_key", type=str, help="OpenAI API key")
parser.add_argument("--api_base", type=str, help="OpenAI API base URL")
parser.add_argument("--model", type=str, help="Model name to use")
parser.add_argument("--system_prompt", type=str, help="System prompt to use")
parser.add_argument("--request", type=str, help="The request to send to the model")
parser.add_argument("--print_raw_response", action="store_true", help="Print the raw response from the model")

args = parser.parse_args()
if args.api_key:
    api_key = args.api_key
if args.api_base:
    api_base = args.api_base
if args.model:
    model = args.model
if args.system_prompt:
    system_prompt = args.system_prompt
if args.print_raw_response:
    print_raw_response = True


# Get the user request from command line. The request MUST be provided as a single string argument.
if len(args.request) == 0:
    print("Please provide a request as a single string argument.")
    exit(1)

request = args.request


client = OpenAI(
    api_key=api_key,
    base_url=api_base,
    http_client = httpx.Client(verify=False)
)

loader = Loader.Loader("Asking..", "Response:", 0.05).start()

chat_response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": request},
    ]
)

loader.stop()



if print_raw_response:
    print("Raw response:", chat_response)
else:
    console = Console()
    renderable_markup = Markdown(chat_response.choices[0].message.content)
    console.print(renderable_markup)
    
    