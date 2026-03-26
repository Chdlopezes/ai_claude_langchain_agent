import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv(".env")

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

print(f"ANTHROPIC_API_KEY: {ANTHROPIC_API_KEY}")
client = Anthropic(
    api_key=ANTHROPIC_API_KEY
)


response = client.messages.create(
    model="claude-opus-4-6",
    max_tokens=16000,
    thinking={"type": "adaptive"},
    output_config={"effort": "high"},
    system="You are an expert consultant in S/4 Hana Cloud Public Edition",
    messages=[{
        "role": "user",
        "content": "Search for where I can find the S/4 Hana Cloud Public Edition scope items documentation?"
    }],
    tools=[{
        "type": "web_search_20260209",
        "name": "web_search",
    }]
   
)

for block in response.content:
    if block.type == "thinking":
        print(f"Thinking: {block.thinking}")
    elif block.type == "text":
        print(f"Response: {block.text}")

