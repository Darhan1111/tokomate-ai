from hello_gemini import ask

pertanyaan = "Buatkan satu kalimat promosi untuk sepatu lari."

# --- Percobaan A: temperature 0 (konsisten) ---
print("=== A. temperature = 0 ===")
for i in range(3):
    jawaban = ask(pertanyaan, temperature=0)
    print(f"Percobaan {i + 1}: {jawaban}\n")

# --- Percobaan B: temperature 1.5 (kreatif) ---
print("=== B. temperature = 1.5 ===")
for i in range(3):
    jawaban = ask(pertanyaan, temperature=1.5)
    print(f"Percobaan {i + 1}: {jawaban}\n")

# KESIMPULAN LATIHAN 2:
# 1. Temperature 0 TIDAK sama persis: 2 dari 3 hampir identik, 1 berbeda kalimat.
#    Artinya temperature 0 = sangat konsisten, tapi tidak dijamin identik.
# 2. Temperature 1.5 di flash-lite hanya sedikit lebih variatif; polanya masih mirip.
#    Model MENGARANG promo (diskon 20%, gratis ongkir) -> contoh hallucination,
#    muncul juga di temperature 0.
# 3. a. Klasifikasi sentimen -> 0, butuh output konsisten
#    b. Caption Instagram    -> 0.8-1.0, variatif tapi terkendali + beri fakta promo di prompt
#    c. Kebijakan retur      -> 0 untuk konsistensi; akurasi dari dokumen kebijakan (RAG), bukan dari temperature