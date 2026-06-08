# API Kode Bank Indonesia

Static API daftar kode bank Indonesia, di-host via **GitHub Pages**.  
Data bersumber dari [ATM Bersama](https://atmbersama.com/banks) — diperbarui otomatis setiap Senin via GitHub Actions.

---

## Endpoint

| Method | URL |
|--------|-----|
| `GET` | `https://<username>.github.io/<repo>/api/list_bank.json` |

---

## Contoh Response

```json
{
  "status": "success",
  "source": "ATM Bersama (https://atmbersama.com/banks)",
  "total": 88,
  "data": [
    {
      "id": 9,
      "name": "Bank Rakyat Indonesia (BRI)",
      "code": "002",
      "image_local": "images/002_Bank_Rakyat_Indonesia__BRI_.png"
    },
    {
      "id": 2,
      "name": "Bank Mandiri",
      "code": "008",
      "image_local": "images/008_Bank_Mandiri.png"
    }
  ]
}
```

## Field

| Field | Tipe | Keterangan |
|-------|------|------------|
| `id` | integer | ID unik bank |
| `name` | string | Nama lengkap bank |
| `code` | string | Kode 3 digit untuk transfer antar bank |
| `image_local` | string \| null | Path logo bank (relatif dari root repo) |

Logo tersedia di folder `images/` dalam format PNG.

---

## Penggunaan

**JavaScript (fetch)**
```js
const res = await fetch('https://<username>.github.io/<repo>/api/list_bank.json');
const { data } = await res.json();

// Cari bank berdasarkan kode
const bri = data.find(b => b.code === '002');
console.log(bri.name); // "Bank Rakyat Indonesia (BRI)"
```

**Dart / Flutter**
```dart
final res = await http.get(
  Uri.parse('https://<username>.github.io/<repo>/api/list_bank.json'),
);
final List banks = jsonDecode(res.body)['data'];
print(banks.first['name']); // Bank Rakyat Indonesia (BRI)
```

**cURL**
```bash
curl https://<username>.github.io/<repo>/api/list_bank.json
```

---

## Struktur Repo

```
├── api/
│   └── list_bank.json       # Data 88 bank (JSON)
├── images/
│   └── *.png                # Logo bank (offline)
├── scripts/
│   └── scrape.py            # Script scraping + download logo
├── .github/workflows/
│   └── update-banks.yml     # Auto-update setiap Senin
└── index.html               # Halaman dokumentasi API
```

---

## Update Manual

Jalankan script berikut untuk update data dan download logo terbaru:

```bash
python3 scripts/scrape.py
```

---

## Deploy ke GitHub Pages

1. Buat repo baru di GitHub
2. Push repo ini:
   ```bash
   git remote add origin https://github.com/<username>/<repo>.git
   git branch -M main
   git push -u origin main
   ```
3. Buka **Settings → Pages** → pilih branch `main`, folder `/` (root)
4. API tersedia di `https://<username>.github.io/<repo>/api/list_bank.json`

---

## Sumber Data

Data diambil dari [ATM Bersama](https://atmbersama.com/banks) milik PT Artajasa Pembayaran Elektronis.
