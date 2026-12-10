from google.genai import types
from hello_gemini import ask_raw

pertanyaan = "Jelaskan kebijakan retur lengkap untuk toko online, termasuk syarat dan langkah-langkahnya."

# --- Percobaan A: batas longgar ---
print("=== A. max_tokens = 1024 ===")
response_a = ask_raw(pertanyaan, max_tokens=1024)
print(response_a.text)

# --- Percobaan B: batas sangat kecil ---
print("\n=== B. max_tokens = 20 ===")
response_b = ask_raw(pertanyaan, max_tokens=20)
print(repr(response_b.text))

# --- Penanganan yang aman ---
def jawab_aman(prompt: str, max_tokens: int) -> str:
    response = ask_raw(prompt, max_tokens=max_tokens)
    alasan = response.candidates[0].finish_reason

    if alasan == types.FinishReason.MAX_TOKENS:
        return ("Maaf, jawabannya cukup panjang. Untuk info lengkap, "
                    "silakan cek halaman Bantuan atau chat CS kami.")
    return response.text


print("\n=== C. Versi aman, max_tokens = 20 ===")
print(jawab_aman(pertanyaan, max_tokens=20))

# KESIMPULAN LATIHAN 3:
# 1. A = STOP (selesai alami, 183 token). B = MAX_TOKENS, teks terputus
#    di tengah kata: '**Syarat Ret'.
# 2. Pelanggan bingung, info penting (misal syarat video unboxing) bisa hilang
#    -> retur ditolak -> komplain, dan toko terlihat tidak profesional.
# 3. max_tokens = batas atas, bukan target; yang dibayar hanya token yang dipakai.
#    Panjang jawaban normal diatur lewat PROMPT; max_tokens adalah rem darurat
#    kalau model ngelantur (mencegah biaya & latency meledak).
# Temuan: model mengarang kebijakan retur (7 hari, video unboxing) -> perlu RAG.