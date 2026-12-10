# ambil_produk.py
# Tarik data produk + ulasan dari API publik DummyJSON, olah dengan Pandas, simpan ke CSV.

# ===== 1. IMPORT =====
import os
import time

import pandas as pd
import requests

# ===== 2. KONFIGURASI =====
BASE_URL = "https://dummyjson.com/products"
FOLDER_DATA = "data"


# ===== 3. FUNGSI-FUNGSI =====
def ambil_produk(limit=0):
    """GET ke API. limit=0 artinya ambil semua produk. Coba ulang maksimal 3 kali."""
    for percobaan in range(1, 4):
        try:
            response = requests.get(BASE_URL, params={"limit": limit}, timeout=10)
            response.raise_for_status()          # error kalau status bukan 2xx
            data = response.json()               # JSON -> dict Python
            print(f"[OK] status {response.status_code}, dapat {len(data['products'])} produk")
            return data["products"]              # list of dict
        except requests.RequestException as e:
            jeda = 2 ** percobaan                # 2, 4, 8 detik
            print(f"[GAGAL] percobaan {percobaan}: {e}. Tunggu {jeda} detik...")
            time.sleep(jeda)
    raise RuntimeError("API tidak bisa dihubungi setelah 3 kali percobaan.")


def buat_tabel_produk(produk_list):
    """list of dict -> DataFrame, ambil kolom penting saja, tambah 1 kolom hitungan."""
    df = pd.DataFrame(produk_list)
    kolom = ["id", "title", "category", "brand", "price", "discountPercentage", "rating", "stock"]
    df = df.reindex(columns=kolom)               # kolom yang tidak ada -> diisi kosong
    df["brand"] = df["brand"].fillna("Tanpa Brand")
    df["harga_diskon"] = (df["price"] * (1 - df["discountPercentage"] / 100)).round(2)
    return df


def buat_tabel_ulasan(produk_list):
    """Setiap produk punya list 'reviews'. Kita 'ratakan' jadi 1 baris per ulasan."""
    baris = []
    for p in produk_list:
        for r in p.get("reviews", []):
            baris.append({
                "product_id": p["id"],
                "product_title": p["title"],
                "rating": r["rating"],
                "comment": r["comment"],
                "date": r["date"],
            })
    return pd.DataFrame(baris)


def ringkas_per_kategori(df):
    """Aggregate: jumlah produk, rata-rata harga & rating, total stok per kategori."""
    ringkasan = (
        df.groupby("category")
        .agg(
            jumlah_produk=("id", "count"),
            rata_harga=("price", "mean"),
            rata_rating=("rating", "mean"),
            total_stok=("stock", "sum"),
        )
        .round(2)
        .sort_values("jumlah_produk", ascending=False)
        .reset_index()
    )
    return ringkasan


# ===== 4. ALUR UTAMA =====
def main():
    os.makedirs(FOLDER_DATA, exist_ok=True)

    produk_list = ambil_produk(limit=0)
    df_produk = buat_tabel_produk(produk_list)
    df_ulasan = buat_tabel_ulasan(produk_list)
    df_kategori = ringkas_per_kategori(df_produk)

    # Filter: produk stok menipis (< 10) dan produk rating tinggi (>= 4.5)
    stok_menipis = df_produk[df_produk["stock"] < 10]
    rating_tinggi = df_produk[df_produk["rating"] >= 4.5]

    df_produk.to_csv(f"{FOLDER_DATA}/produk.csv", index=False)
    df_ulasan.to_csv(f"{FOLDER_DATA}/ulasan.csv", index=False)
    df_kategori.to_csv(f"{FOLDER_DATA}/ringkasan_kategori.csv", index=False)

    print(f"\nTotal produk : {len(df_produk)}")
    print(f"Total ulasan : {len(df_ulasan)}")
    print(f"Stok < 10    : {len(stok_menipis)} produk")
    print(f"Rating >= 4.5: {len(rating_tinggi)} produk")
    print("\n5 kategori dengan produk terbanyak:")
    print(df_kategori.head(5).to_string(index=False))
    print(f"\nFile tersimpan di folder '{FOLDER_DATA}/'")


if __name__ == "__main__":
    main()