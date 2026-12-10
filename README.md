# TokoMate AI

AI assistant for online stores — answers customer questions, searches products by meaning, and analyzes review sentiment.
_Asisten AI untuk toko online — menjawab pertanyaan pelanggan, mencari produk berdasarkan makna, dan menganalisis sentimen ulasan._

> 🚧 **Status:** v0.1 — Module 01 of a 20-module AI Engineering learning path.
> _Proyek portofolio yang dibangun bertahap selama 20 modul belajar AI Engineering._

---

## 🇬🇧 English

### What is TokoMate AI

TokoMate AI is a portfolio project that grows into a full AI assistant for e-commerce: RAG-based customer service, semantic product search, review sentiment analysis, and an agent that can check stock and orders — deployed as an API on the cloud.

### Architecture (v0)

![Architecture v0](docs/arsitektur-v0.png)

Semantic product search flow across 4 layers: **Application** (search bar → API) → **Inference** (query embedder → retriever → filter & ranker) → **Model** (embedding model) → **Data source** (vector DB, product catalog, search log).

### What's inside (v0.1)

| File                                                               | Description                                                                                                               |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------- |
| `hello_gemini.py`                                                  | Reusable `ask()` / `ask_raw()` helpers for the Gemini API, with retry on rate limits and token logging                    |
| `list_models.py`                                                   | Lists Gemini models available to your API key                                                                             |
| `latihan_01.py` – `latihan_08.py`, `chat_loop.py`, `chat_ingat.py` | Module 01 exercises: system instructions, temperature, max tokens, chat memory, sentiment classification, cost estimation |

### How to run

```powershell
git clone https://github.com/<your-username>/tokomate-ai.git
cd tokomate-ai
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
GEMINI_API_KEY=your-api-key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Then run:

```powershell
python hello_gemini.py
```

## Data

Product catalog and customer reviews are pulled from the public DummyJSON API
with `ambil_produk.py` (requests + pandas) and saved as CSV in `data/`:

| File                   | Rows | Description                                         |
| ---------------------- | ---- | --------------------------------------------------- |
| produk.csv             | 194  | one row per product: category, price, rating, stock |
| ulasan.csv             | 582  | one row per review: rating, comment, date           |
| ringkasan_kategori.csv | 24   | product count, avg price, avg rating per category   |

## Run: `python ambil_produk.py`

## 🇮🇩 Bahasa Indonesia

### Apa itu TokoMate AI

TokoMate AI adalah proyek portofolio yang dikembangkan menjadi asisten AI lengkap untuk e-commerce: customer service berbasis RAG, pencarian produk semantik, analisis sentimen ulasan, dan agent yang bisa mengecek stok dan pesanan — di-deploy sebagai API di cloud.

### Arsitektur (v0)

Lihat diagram di atas. Alur pencarian produk semantik melewati 4 layer: **Application** (search bar → API) → **Inference** (query embedder → retriever → filter & ranker) → **Model** (embedding model) → **Data source** (vector DB, katalog produk, search log).

### Cara menjalankan

1. Clone repo, buat virtual environment dengan Python 3.12, lalu `pip install -r requirements.txt` (perintah lengkap ada di bagian English).
2. Buat file `.env` berisi `GEMINI_API_KEY` dan `GEMINI_MODEL`.
3. Jalankan `python hello_gemini.py`.

> ⚠️ File `.env` berisi API key dan **tidak boleh** di-commit. Sudah tercantum di `.gitignore`.

---

## Tech stack

Python 3.12 · Google Gen AI SDK (`google-genai`) · python-dotenv · Git/GitHub

## Roadmap

- [x] **Module 01** — AI architecture & first Gemini API request
- [ ] Module 02–03 — Python, data pipeline
- [ ] Module 04–05 — Sentiment model (classic ML & pre-trained)
- [ ] Module 07–08 — Embeddings & semantic product search
- [ ] Module 11–12 — RAG chatbot & tool-using agent
- [ ] Module 13–14 — FastAPI backend & Cloud Run deployment
- [ ] Module 15–20 — Monitoring, optimization, guardrails, system design

Module 02: product data pipeline (in progress).
