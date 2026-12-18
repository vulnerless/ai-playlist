# AI Playlist

Pick a few songs you like and Gemini suggests twelve more, with a short reason
for each one and a link that opens it on Spotify.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env        # then put your Gemini key in it
python3 app.py
```

Get a free key at https://aistudio.google.com/apikey

Then open http://127.0.0.1:5001

## Files

- `app.py` — the Flask page, one route for both the form and the result
- `ai.py` — builds the prompt, calls Gemini, parses the answer
- `songs.py` — the artists and songs you can pick from
- `templates/index.html` — the page
- `static/style.css` — the stylesheet

## How it works

1. The page lists artists. Clicking one opens its songs.
2. You tick at least three songs.
3. `ai.py` puts them in a prompt and asks Gemini for twelve more, each as
   `Song | Artist | reason`.
4. The answer is split on `|`. Lines that do not have three parts are dropped,
   which is what keeps a stray sentence from the model out of the table.
5. Each suggestion gets a Spotify search link and the table is shown.

## Notes

- The Gemini API answers `503` when it is busy, so `ask_gemini` tries three
  times before giving up.
- The model sometimes invents a song that does not exist. The Spotify link
  then finds nothing, which is the easiest way to spot it.
- `.env` holds the API key and is not committed.
