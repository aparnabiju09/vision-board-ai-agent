from anthropic import Anthropic
from dotenv import load_dotenv
import os

# Load your API key
load_dotenv()
api_key = os.getenv('ANTHROPIC_API_KEY')

print("Testing connection to Claude...")

# Create client
client = Anthropic(api_key=api_key)

# Ask Claude to say hello
message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=100,
    messages=[
        {"role": "user", "content": "Say hello and tell me you're ready to help with my vision board goals!"}
    ]
)

print("\nClaude says:")
print(message.content[0].text)