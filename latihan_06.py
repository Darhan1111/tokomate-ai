from hello_gemini import ask

# (ulasan, label_menurut_saya)
data_uji = [
    ("Barang sesuai deskripsi, pengiriman cepat. Mantap!", "positif"),
    ("Kemasan penyok, isinya retak. Kecewa banget.", "negatif"),
    ("Biasa saja", "netral"),
    ("barang bagus tapi kurirnya lama", "netral"),   # ambigu → pilih label terdekat
    ("barang salah", "negatif"),                     # salah kirim → pelanggan kecewa
]

SYSTEM = (
    "Kamu adalah classifier sentimen ulasan produk toko online. "
    "Baca ulasan dari pengguna, lalu jawab dengan SATU kata saja: "
    "positif, negatif, atau netral. "
    "Jangan tambahkan penjelasan, tanda baca, atau kata lain."
)

LABEL_VALID = {"positif", "negatif", "netral"}

benar = 0

for ulasan, label_manual in data_uji:
    jawaban = ask(ulasan, system=SYSTEM, temperature=0)
    label_ai = jawaban.strip().lower()

    if label_ai not in LABEL_VALID:
        label_ai = f"TIDAK VALID ({label_ai})"

    cocok = label_ai == label_manual
    if cocok:
        benar += 1

    tanda = "✅" if cocok else "❌"
    print(f"{tanda} AI: {label_ai:10} | Saya: {label_manual:10} | {ulasan}\n")

print(f"Akurasi: {benar}/{len(data_uji)} = {benar / len(data_uji):.0%}")

print("\n=== TANTANGAN: semua ulasan dalam 1 request ===")

SYSTEM_BATCH = (
    "Kamu adalah classifier sentimen ulasan produk. "
    "Kamu akan menerima beberapa ulasan bernomor. "
    "Jawab HANYA dengan label untuk setiap ulasan sesuai urutan, "
    "dipisah koma, tanpa nomor dan tanpa penjelasan. "
    "Label yang boleh: positif, negatif, netral. "
    "Contoh jawaban untuk 3 ulasan: positif, negatif, netral"
)

# 1. Gabungkan semua ulasan jadi satu teks bernomor
teks_gabungan = "\n".join(
    f"{i + 1}. {ulasan}" for i, (ulasan, _) in enumerate(data_uji)
)

# 2. Kirim SEKALI ke Gemini, lalu pecah jawabannya per koma
jawaban = ask(teks_gabungan, system=SYSTEM_BATCH, temperature=0)
label_batch = [x.strip().lower() for x in jawaban.split(",")]

# 3. Validasi: jumlah label harus sama dengan jumlah ulasan
if len(label_batch) != len(data_uji):
    print(f"⚠️ Jumlah label tidak cocok: dapat {len(label_batch)}, "
          f"harusnya {len(data_uji)}.")
    print(f"Jawaban mentah model: {jawaban!r}")
else:
    # 4. Bandingkan setiap label AI dengan label manual
    benar_batch = 0
    for (ulasan, label_manual), label_ai in zip(data_uji, label_batch):
        if label_ai not in LABEL_VALID:
            label_ai = f"TIDAK VALID ({label_ai})"

        cocok = label_ai == label_manual
        if cocok:
            benar_batch += 1

        tanda = "✅" if cocok else "❌"
        print(f"{tanda} AI: {label_ai:10} | Saya: {label_manual:10} | {ulasan}")

    print(f"\nAkurasi batch: {benar_batch}/{len(data_uji)} "
          f"= {benar_batch / len(data_uji):.0%}")

# KESIMPULAN LATIHAN 6:
# 1. Akurasi tercatat 3/5 (60%), tapi 2 "kesalahan" disebabkan kunci jawaban saya
#    memakai label di luar pilihan model ("ambigu", "salah kirim produk").
#    Jawaban model sebenarnya masuk akal: "barang salah" -> negatif,
#    "bagus tapi kurirnya lama" -> netral. Dengan label yang konsisten,
#    akurasinya kemungkinan 5/5.
#    Pelajaran: label kunci jawaban HARUS sama dengan label yang diizinkan untuk model.
#
# 2. Ulasan ambigu bisa diberi label berbeda oleh orang berbeda, jadi "benar/salah"
#    model juga tergantung definisi label yang kita tetapkan di awal.
#    Model bahkan memakai thinking lebih banyak (105-160 token) di ulasan ambigu.
#
# 3. Akurasi B dan C sama, bedanya cara proses:
#    - Batch lebih hemat: 1 request vs 5, token input 123 vs 274 (55% lebih hemat),
#      karena system instruction hanya dikirim sekali.
#    - Batch lebih berisiko: kalau 1 label hilang, semua label bergeser;
#      kalau request gagal, semua ulasan gagal.
#    - Dengan 5 data saja, hasil "sama" belum bisa dijadikan bukti; butuh ratusan data.