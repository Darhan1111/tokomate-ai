from hello_gemini import ask_raw

total_input = 0
total_output = 0
jumlah_pertanyaan = 0

print("Chat TokoMate (ketik 'keluar' untuk berhenti)")

while True:
    pesan = input("Kamu: ")

    if pesan.strip().lower() == "keluar":
        break

    if pesan.strip() == "":
        continue

    response = ask_raw(pesan)
    print(f"Bot: {response.text}\n")

    usage = response.usage_metadata
    total_input += usage.prompt_token_count                    # TODO 1
    total_output += (usage.candidates_token_count or 0)        # TODO 2
    jumlah_pertanyaan += 1                                     # TODO 3

print("\n=== Ringkasan sesi ===")
print(f"Jumlah pertanyaan : {jumlah_pertanyaan}")
print(f"Total token input : {total_input}")
print(f"Total token output: {total_output}")
print("Sampai jumpa!")

# KESIMPULAN LATIHAN 4 + 5:
# 1. total_input dan total_output dibuat di luar loop karena kalau di dalam loop,
#    nilainya akan di-reset ke 0 setiap kali loop berputar,
#    sehingga total akhirnya hanya berisi token pertanyaan terakhir.
#
# 2. Saat ditanya "siapa nama saya?", model menjawab tidak tahu.
#    Penyebabnya: setiap ask_raw() hanya mengirim jawaban saat itu, tanpa mengingat riwayat percakapan sebelumnya.
#    Buktinya: token input tetap sekitar 24 token di setiap pertanyaan, tidak bertambah.
#
# 3. Rata-rata token per pertanyaan:
#    input  = 95 ÷ 4 = 23 token
#    output = 88 ÷ 4 = 22 token