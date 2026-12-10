# latihan_08.py — estimasi biaya TokoMate (tanpa memanggil API)

# === 1. ISI DENGAN ANGKAMU SENDIRI ===
HARGA_INPUT = 0.30      # USD per 1 juta token input  (ganti dengan harga Flash-Lite!)
HARGA_OUTPUT = 2.50     # USD per 1 juta token output (sudah termasuk thinking)
KURS = 18_372           # Rp per 1 USD (ganti dengan kurs hari ini)

AVG_INPUT = 23.75       # dari Latihan 5: 95 / 4
AVG_OUTPUT = 22         # dari Latihan 5: 88 / 4
AVG_PESAN = 11          # perkiraan token 1 pesan pendek user

PELANGGAN_PER_HARI = 1_000
HARI_PER_BULAN = 30


# === 2. FUNGSI BANTU ===
def biaya_usd(token_input: float, token_output: float) -> float:
    """Biaya dalam USD untuk sejumlah token input & output."""
    return (token_input * HARGA_INPUT + token_output * HARGA_OUTPUT) / 1_000_000


def token_chat(giliran: int) -> tuple[float, float]:
    """Total token input & output untuk SATU sesi chat yang mengingat riwayat.
    Setiap giliran mengirim ulang semua isi giliran sebelumnya."""
    total_in = 0
    total_out = 0
    input_giliran = AVG_INPUT
    for _ in range(giliran):
        total_in += input_giliran
        total_out += AVG_OUTPUT
        input_giliran += AVG_OUTPUT + AVG_PESAN   # riwayat bertambah
    return total_in, total_out


def rupiah(usd: float) -> str:
    return f"Rp {usd * KURS:,.0f}".replace(",", ".")


sesi_per_bulan = PELANGGAN_PER_HARI * HARI_PER_BULAN

# === 3. SKENARIO ===
print(f"Asumsi: {PELANGGAN_PER_HARI:,} pelanggan/hari x {HARI_PER_BULAN} hari "
      f"= {sesi_per_bulan:,} sesi/bulan\n")

# A. 1 pertanyaan per pelanggan (soal asli Latihan 8)
a = biaya_usd(AVG_INPUT, AVG_OUTPUT)
print(f"A. 1 pertanyaan/pelanggan      : {rupiah(a * sesi_per_bulan)}/bulan")

# B. 5 pertanyaan per pelanggan, TANPA ingatan (seperti chat_loop.py)
b = biaya_usd(AVG_INPUT * 5, AVG_OUTPUT * 5)
print(f"B. 5 pertanyaan, tanpa ingatan : {rupiah(b * sesi_per_bulan)}/bulan")

# C. 5 giliran per pelanggan, DENGAN ingatan (seperti chat_ingat.py)
c = biaya_usd(*token_chat(5))
print(f"C. 5 giliran, dengan ingatan   : {rupiah(c * sesi_per_bulan)}/bulan")

# D. 50 giliran per pelanggan, DENGAN ingatan
d = biaya_usd(*token_chat(50))
print(f"D. 50 giliran, dengan ingatan  : {rupiah(d * sesi_per_bulan)}/bulan")

print(f"\nC lebih mahal {c / b:.1f}x dari B untuk jumlah pertanyaan yang sama.")
print(f"D lebih mahal {d / c:.1f}x dari C, padahal giliran hanya 10x lebih banyak.")

# KESIMPULAN LATIHAN 8:
# 1. Flash-Lite (input $0.30, output $2.50), kurs Rp18.372:
#    skenario A = Rp34.241/bulan, sekitar 3,8x lebih murah dari Flash (±Rp128.800).
#    Skenario realistis C (5 giliran) = Rp225.769/bulan untuk 1.000 pelanggan/hari.
# 2. Setiap giliran mengirim ulang semua riwayat, jadi token input PER GILIRAN naik
#    linear (+35 token), dan TOTAL per sesi naik kuadratik (bukan eksponensial).
#    Akibatnya 10x giliran -> ±37x biaya.
# 3. Cara menekan biaya tanpa membatasi pelanggan:
#    - sliding window / ringkasan riwayat chat (Latihan 7)
#    - prompt "jawab singkat" + max_tokens wajar, karena output 8x lebih mahal (Latihan 3)
#    - batch untuk tugas belakang layar seperti klasifikasi ulasan (Latihan 6)
#    - model routing: Flash-Lite untuk pertanyaan sederhana