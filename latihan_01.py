from hello_gemini import ask

pertanyaan = "Berapa lama proses retur barang?"

# --- Percobaan A: asisten CS biasa (system default) ---
print("=== A. Asisten CS biasa ===")
jawaban_a = ask(pertanyaan)
print(jawaban_a)

# --- Percobaan B: asisten bajak laut ---
print("\n=== B. Asisten bajak laut ===")
jawaban_b = ask(
    pertanyaan,
    system="Kamu asisten toko online yang selalu menjawab dengan gaya bajak laut. Jawab singkat.",
)
print(jawaban_b)