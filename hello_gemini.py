# hello_gemini.py — fungsi dasar untuk memanggil Gemini API
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")
DEFAULT_SYSTEM = (
    "Kamu asisten customer service toko online. "
    "Jawab singkat dan sopan dalam bahasa Indonesia."
)

if not API_KEY:
    raise SystemExit("GEMINI_API_KEY belum ada. Cek file .env kamu.")

client = genai.Client(api_key=API_KEY)


def ask_raw(
    prompt: str,
    temperature: float = 0.7,
    system: str = DEFAULT_SYSTEM,
    max_tokens: int = 1024,
):
    """Kirim prompt ke Gemini, kembalikan objek response lengkap (teks + usage)."""
    config = types.GenerateContentConfig(
        system_instruction=system,
        temperature=temperature,
        max_output_tokens=max_tokens,
        thinking_config=types.ThinkingConfig(thinking_level="LOW"),
    )
    for attempt in range(3):
        try:
            start = time.perf_counter()
            response = client.models.generate_content(
                model=MODEL, contents=prompt, config=config
            )
            elapsed = time.perf_counter() - start
            usage = response.usage_metadata
            print(f"[{MODEL}] {elapsed:.2f} detik | "
                  f"input {usage.prompt_token_count} token, "
                  f"thinking {usage.thoughts_token_count or 0} token, "
                  f"jawaban {usage.candidates_token_count or 0} token | "
                  f"selesai karena: {response.candidates[0].finish_reason}")
            return response
        except errors.ClientError as e:
            if e.code == 429:
                wait = 2 ** attempt * 5
                print(f"Rate limit, tunggu {wait} detik...")
                time.sleep(wait)
            else:
                raise
    raise RuntimeError("Gagal setelah 3 kali mencoba.")


def ask(prompt: str, **kwargs) -> str:
    """Versi ringkas: hanya kembalikan teks jawaban."""
    return ask_raw(prompt, **kwargs).text


if __name__ == "__main__":
    print(ask("Halo! Berapa lama biasanya proses retur barang?"))