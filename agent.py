import requests
import trafilatura
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

MODEL = "nex-agi/nex-n2-pro:free"

def web_fetch(url):

    downloaded = trafilatura.fetch_url(url)

    if not downloaded:
        return "Could not fetch page."

    text = trafilatura.extract(downloaded)

    return text[:3000] if text else "No content found."
def web_search(query):

    url = "https://google.serper.dev/search"

    headers = {
        "X-API-KEY": os.environ["SERPER_API_KEY"],
        "Content-Type": "application/json"
    }

    payload = {"q": query}

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    return response.json()

messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant."
    }
]

while True:

    user_input = input("You: ")

    if user_input.lower() == "quit":
        break

    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )
    # perform search, fetch first result, ask model, and append assistant reply
    search_results = web_search(user_input)

    first_link = None
    try:
        first_link = search_results["organic"][0]["link"]
    except Exception:
        print("No search results found.")
        continue

    page_content = web_fetch(first_link)

    prompt = f"""
Question:
{user_input}

Web page content:
{page_content}

Answer the question using the information above.
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response.choices[0].message.content
    print(f"\nAgent: {answer}\n")

    messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

# LOOP KE BAHAR
results = web_search("IIT Delhi")

print(results["organic"][0]["title"])
print(results["organic"][0]["link"])

content = web_fetch(
    results["organic"][0]["link"]
)

print(content[:500])