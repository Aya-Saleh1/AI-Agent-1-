import argparse
import os
from prompts import system_prompt 
from dotenv import load_dotenv
from openai import OpenAI

from call_function import available_functions , call_function
import json 

def generate_content(client , msg ) : 
    return client.chat.completions.create(
        model = "openrouter/free" , 
        messages = msg , 
        temperature = 0, 
        tools = available_functions 
    )
def main():
    load_dotenv()

    api_key = os.environ.get("OPENROUTER_API_KEY")

    if api_key is None:
        raise RuntimeError("OPENROUTER_API_KEY was not found.")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument(
        "user_prompt",
        type=str,
        help="User prompt"
    )
    parser.add_argument(
        "--verbose" , 
        action = "store_true" , 
        help = "Enable verbose output"
    )

    args = parser.parse_args()

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    messages=[
           { 
                "role": "system",
                "content": system_prompt,
            }, 
            {
            
                "role": "user",
                "content": args.user_prompt,
            } 
            
        ]
    for i in range(20) : 
     response = generate_content(client , messages)

     if response.usage is None:
        raise RuntimeError("No usage information was returned.")
    
     if args.verbose : 
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
     message = response.choices[0].message
     messages.append(message)
     if message.tool_calls:
       for tool_call in message.tool_calls:

        result_message = call_function(
            tool_call,
            args.verbose,
        )
       messages.append(result_message)
       if not result_message["content"]:
            raise RuntimeError(
                "Function returned no content."
            )

       if args.verbose:
            print(f"-> {result_message['content']}")

     else:
      print(message.content)
      return 
    print("Error: Maximum iterations reached.")
if __name__ == "__main__":
     main()