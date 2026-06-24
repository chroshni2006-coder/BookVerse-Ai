from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

user_interest = input(
    "Describe the kind of books you like: "
)

prompt = f"""
The user likes:

{user_interest}

Identify:

1. Genre

2. Top 5 book recommendations

3. Short reason for each recommendation
"""

response = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],
    model="llama-3.3-70b-versatile"
)

print(response.choices[0].message.content)