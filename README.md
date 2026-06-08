# API Kode Bank Indonesia

Static API daftar kode bank Indonesia, di-host via **GitHub Pages**.  
Data bersumber dari [ATM Bersama](https://atmbersama.com/banks) 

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

### Fetch daftar bank

**JavaScript (fetch)**
```js
const BASE = 'https://<username>.github.io/<repo>';

const res = await fetch(`${BASE}/api/list_bank.json`);
const { data } = await res.json();

// Cari bank berdasarkan kode
const bri = data.find(b => b.code === '002');
console.log(bri.name); // "Bank Rakyat Indonesia (BRI)"
```

**Dart / Flutter**
```dart
const base = 'https://<username>.github.io/<repo>';

final res = await http.get(Uri.parse('$base/api/list_bank.json'));
final List banks = jsonDecode(res.body)['data'];
print(banks.first['name']); // Bank Rakyat Indonesia (BRI)
```

**cURL**
```bash
curl https://<username>.github.io/<repo>/api/list_bank.json
```

---

### Menampilkan logo bank

Field `image_local` berisi path relatif dari root repo.  
URL lengkap gambar = `BASE_URL + "/" + image_local`

**JavaScript**
```js
const BASE = 'https://<username>.github.io/<repo>';

const res = await fetch(`${BASE}/api/list_bank.json`);
const { data } = await res.json();

data.forEach(bank => {
  const imgUrl = bank.image_local ? `${BASE}/${bank.image_local}` : null;
  console.log(`${bank.name} → ${imgUrl}`);
  // "Bank Rakyat Indonesia (BRI) → https://.../images/002_Bank_Rakyat_Indonesia__BRI_.png"
});
```

**HTML**
```html
<img src="https://<username>.github.io/<repo>/images/002_Bank_Rakyat_Indonesia__BRI_.png"
     alt="Bank Rakyat Indonesia (BRI)"
     width="120" />
```

**Dart / Flutter (`Image.network`)**
```dart
const base = 'https://<username>.github.io/<repo>';

// Setelah fetch list_bank.json:
final bank = banks.first;
final imageUrl = '${base}/${bank['image_local']}';

Image.network(
  imageUrl,
  width: 120,
  errorBuilder: (_, __, ___) => const Icon(Icons.account_balance),
);
```

> `image_local` bisa bernilai `null` jika logo bank tidak tersedia.  
> Selalu tambahkan fallback/error handler saat menampilkan gambar.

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
│   └── update-banks.yml    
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
