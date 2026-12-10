from google.genai import types, errors
from hello_gemini import client, MODEL, DEFAULT_SYSTEM

config = types.GenerateContentConfig(
    system_instruction=DEFAULT_SYSTEM,
    temperature=0.7,
    max_output_tokens=1024,
    thinking_config=types.ThinkingConfig(thinking_level="LOW"),
)

# Buat "sesi chat" yang menyimpan riwayat percakapan
chat = client.chats.create(model=MODEL, config=config)

total_input = 0
total_output = 0
giliran = 0

print("Chat TokoMate + ingatan (ketik 'keluar' untuk berhenti)")

while True:
    pesan = input("Kamu: ")

    if pesan.strip().lower() == "keluar":
        break

    if pesan.strip() == "":
        continue

    try:
        response = chat.send_message(pesan)
    except errors.ClientError as e:
        print(f"⚠️ Error dari Gemini ({e.code}). Coba lagi sebentar.\n")
        continue

    giliran += 1
    usage = response.usage_metadata
    total_input += usage.prompt_token_count
    total_output += (usage.candidates_token_count or 0)

    print(f"Bot: {response.text}")
    print(f"     [giliran {giliran}: input {usage.prompt_token_count} token, "
          f"output {usage.candidates_token_count or 0} token]\n")

print("\n=== Ringkasan sesi ===")
print(f"Jumlah giliran    : {giliran}")
print(f"Total token input : {total_input}")
print(f"Total token output: {total_output}")
print(f"Isi riwayat chat  : {len(chat.get_history())} pesan")
print("Sampai jumpa!")

# KESIMPULAN LATIHAN 7:
# 1. Apakah bot ingat nama dan ukuran sepatu di giliran 3? Apa bedanya dengan Latihan 4?iya bot ingat karena riwayat percakapan disimpan di chat object, sehingga setiap kali mengirim pesan baru, riwayat lama dikirim ulang ke model.kalau bot di latihan 4 tidak ingat karena setiap kali mengirim pesan baru, riwayat lama tidak dikirim ulang ke model.
#
# 2. Token input per giliran: giliran 1 =24, giliran 2 =48, giliran 3 = 95.
#    Kenapa angkanya terus naik, padahal pesan saya pendek-pendek? karena setiap kali mengirim pesan baru, riwayat percakapan lama dikirim ulang ke model, sehingga jumlah token input bertambah.
#
# 3. Kalau pelanggan chat 50 giliran, apa yang terjadi pada biaya dan kecepatan? biaya tambah karena jumlah token input bertambah, sehingga biaya per giliran juga bertambah. kecepatan juga berkurang karena model harus memproses lebih banyak token input.
#    Ide solusinya apa? (petunjuk: apakah semua riwayat lama perlu dikirim ulang?) tidak semua riwayat lama perlu dikirim ulang, cukup beberapa pesan terakhir saja yang relevan dengan konteks percakapan saat ini.