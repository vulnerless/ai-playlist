# asks gemini for song suggestions

import os
import time

from google import genai

PROMPT = """Here are songs someone likes:

{songs}

Suggest 12 other songs they would enjoy. Do not repeat any song above.
Answer with one song per line, nothing else:
Song | Artist | short reason why it fits
"""


def get_key():
    # read the .env file that sits next to this script
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    if os.path.exists(path):
        for line in open(path):
            if "=" in line and not line.startswith("#"):
                name, value = line.split("=", 1)
                os.environ.setdefault(name.strip(), value.strip())

    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("No API key. Copy .env.example to .env and add your key.")
    return key


def ask_gemini(prompt):
    client = genai.Client(api_key=get_key())
    # gemini is sometimes busy and answers 503, so try a few times
    for i in range(3):
        try:
            return client.models.generate_content(
                model="gemini-3.5-flash-lite", contents=prompt).text
        except Exception:
            if i == 2:
                raise
            time.sleep(2)


def recommend(liked):
    answer = ask_gemini(PROMPT.format(songs="\n".join(liked)))

    songs = []
    for line in answer.strip().split("\n"):
        parts = [p.strip() for p in line.strip("-* ").split("|")]
        if len(parts) == 3:
            songs.append(parts)
    return songs
