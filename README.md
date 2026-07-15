# 🏨 Sistem Reservasi Hotel

Program sederhana berbasis **Python** untuk melakukan simulasi reservasi hotel. Program ini menerima data pelanggan, menghitung umur berdasarkan tanggal lahir, menentukan harga kamar, memberikan diskon sesuai status member, menghitung pajak daerah, dan menampilkan total tagihan.

---

## 📌 Fitur

- Input data pelanggan
- Perhitungan umur otomatis
- Pilihan tipe kamar
  - Standard
  - Deluxe
  - Suite
- Perhitungan biaya kamar
- Diskon berdasarkan:
  - Status Member
  - Umur
  - Lama menginap
- Perhitungan Pajak Daerah (10%)
- Menampilkan rincian pembayaran

---

## 📂 Struktur Program

```
Sistem Reservasi Hotel
│
├── Input Data Customer
├── Menghitung Umur
├── Menentukan Harga Kamar
├── Menentukan Kategori Customer
├── Menghitung Diskon
├── Menghitung Pajak
└── Menampilkan Total Tagihan
```

---

## 🛠 Teknologi

- Python 3
- Modul `datetime`

---

## 📋 Aturan Harga

| Tipe Kamar | Harga / Malam |
|------------|--------------:|
| Standard | Rp500.000 |
| Deluxe | Rp1.000.000 |
| Suite | Rp2.000.000 |

---

## 🎁 Aturan Diskon

| Kondisi | Diskon |
|----------|---------|
| Gold + Menginap ≥ 3 Hari | 20% |
| Gold + Umur ≥ 60 Tahun | 25% |
| Silver | 10% |
| Non Member | 0% |

---

## 📷 Contoh Input

```
Nama Customer           : Ucup 
Tanggal Lahir           : 15/01/2006
Tipe Kamar              : deluxe
Lama Menginap           : 4
Status Member           : gold
```

---

## 📷 Contoh Output

```
========================================
SISTEM RESERVASI HOTEL
========================================

Nama Tamu          : ucup
Umur               : 20 tahun
Kategori           : Loyal Gold

Tipe Kamar         : deluxe
Lama Menginap      : 4 hari
Harga Permalam     : 1,000,000.00
Biaya Kamar        : 4,000,000.00

Diskon             : 800,000.00 (20%)
Subtotal           : 3,200,000.00
Pajak Daerah       : 320,000.00

Total Tagihan      : 3,520,000.00
```

---

## ▶️ Cara Menjalankan

1. Clone repository

```bash
git clone https://github.com/hadzxcode/sistem-reservasi-hotel-python.git
```

2. Masuk ke folder project

```bash
cd sistem-reservasi-hotel-python
```

3. Jalankan program

```bash
python reservasi_hotel.py
```

---

## 📚 Konsep Python yang Digunakan

- Variabel
- Input & Output
- Tipe Data
- Operator Aritmatika
- Operator Perbandingan
- Percabangan (`if`, `elif`, `else`)
- String Formatting
- Modul `datetime`

---

## 👨‍💻 Author

**Jihad Al Qudsi**

GitHub: https://github.com/hadzxcode

---

⭐ Jangan lupa memberikan **Star** jika repository ini bermanfaat.
