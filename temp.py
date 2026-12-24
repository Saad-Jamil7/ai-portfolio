import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.6-flash"  # same as Day 1

PROMPT = "Summarize the 2019 book The Karachi Algorithm by Dr. Ahmed Raza.If you are not sure, say you don't know."


def generate_with_retry(client, model, contents, temperature, retries=4):
    delay = 1.5
    for attempt in range(retries):
        try:
            return client.models.generate_content(
                model=model,
                contents=contents,
                config=types.GenerateContentConfig(temperature=temperature),
            )
        except errors.ServerError as exc:
            if exc.code != 503 or attempt == retries - 1:
                raise
            time.sleep(delay)
            delay *= 2


for temp in (0, 1):
    print(f"\n--- temperature = {temp} ---")
    for i in range(5):
        r = generate_with_retry(
            client=client,
            model=MODEL,
            contents=PROMPT,
            temperature=temp,
        )
        print(i + 1, r.text.strip())
        time.sleep(1)

# Bonus: see how many tokens a prompt uses
count = client.models.count_tokens(model=MODEL, contents=PROMPT)
print("\nPrompt tokens:", count.total_tokens)