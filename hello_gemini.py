import os
import time
from dotenv import load_dotenv
from google import genai  
from google.genai import types, errors

load_dotenv()  # baca GEMINI_API_KEY dari file .env

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")  # default ke model Gemini 3.5 Flash

if not  API_KEY:
    raise SystemExit("GEMINI_API_KEY belum ada. Cek file .env kamu.")

client = genai.Client(api_key=API_KEY)  # pakai GEMINI_API_KEY dari env var

def ask(prompt: str, temperature: float = 0.7) -> str:
    """Kirim satu prompt ke Gemini dan kembalikan teks jawabannya"""
    config = types.GenerateContentConfig(
        system_instruction="Kamu asisten customer service toko online. Jawab singkat dan sopan dalam bahasa Indonesia.",
        temperature=temperature,
        max_output_tokens=1024,       # batas TOTAL token output (thinking + jawaban)
        thinking_config=types.ThinkingConfig(
            thinking_level="LOW"      # pertanyaan simpel tidak perlu mikir panjang
        ),
    )
    for attempt in range(3):  # coba maksimal 3 kali kalau error
        try:
            start = time.perf_counter()
            response = client.models.generate_content(
                model=MODEL,contents=prompt,config=config
                )
            elapsed = time.perf_counter() - start
            usage = response.usage_metadata
            print(f"[{MODEL}] {elapsed:.2f} detik | "
                  f"input {usage.prompt_token_count} token, "
                  f"thinking {usage.thoughts_token_count or 0} token, "
                  f"jawaban {usage.candidates_token_count} token | "
                  f"selesai karena: {response.candidates[0].finish_reason}")
            return response.text
        except errors.ClientError as e:
            if e.code == 429:
                wait = 2 ** attempt * 5
                print(f"Rate limit. Tunggu {wait} detik...")
                time.sleep(wait) 
            else:
                raise
    raise RuntimeError("Gagal setelah 3 kali mencoba")

if __name__ == "__main__":
    print(ask("Halo! Berapa lama biasanya proses retur barang?"))  