# list_models.py — tampilkan model Gemini yang bisa dipakai untuk generate teks
from dotenv import load_dotenv
from google import genai

load_dotenv()                 # baca GEMINI_API_KEY dari file .env
client = genai.Client()       # otomatis memakai env var GEMINI_API_KEY

for m in client.models.list():
    if "generateContent" in (m.supported_actions or []):
        print(f"{m.name:45} input max: {m.input_token_limit:>9,} token")