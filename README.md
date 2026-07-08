
## Fitur

- Memuat (load) gambar aksara Jawa dari komputer
- Menampilkan preview gambar yang dipilih
- Melakukan klasifikasi citra menggunakan model MobileNetV2
- Menampilkan hasil prediksi kelas aksara Jawa
- Menampilkan nilai confidence (tingkat keyakinan model)
- Menampilkan nama file yang dipilih
- Menampilkan status proses klasifikasi

---

## Library yang Digunakan

- TensorFlow
- Keras
- NumPy
- Pillow (PIL)
- Tkinter

---

## Struktur File

```
GUI_klasifikasi_aksara_jawa
│
├── app.py
├── model.h5
├── class_names.txt
├── requirements.txt
└── README.md
```

---

## Cara Menjalankan Program

### 1. Clone atau download repository

```bash
git clone https://github.com/MelshaAmanda/GUI_klasifikasi_aksara_jawa.git
```

atau download repository dalam bentuk ZIP kemudian ekstrak.

### 2. Masuk ke folder project (di terminal baru)

```bash
cd GUI_klasifikasi_aksara_jawa
```

### 3. Install seluruh library (di terminal)

```bash
pip install -r requirements.txt
```

### 4. Jalankan aplikasi (di terminal)

```bash
python app.py
```

---

## Petunjuk Penggunaan

1. Jalankan program menggunakan perintah:**(di terminal)**

   ```bash
   python app.py
   ```

2. Setelah jendela aplikasi muncul, klik tombol **Load Gambar**.

3. Pilih file gambar aksara Jawa dengan format:
   - JPG
   - JPEG
   - PNG

4. Gambar yang dipilih akan ditampilkan pada bagian **Preview Gambar**.

5. Klik tombol **Klasifikasi**.

6. Program akan melakukan proses klasifikasi menggunakan model MobileNetV2.

7. Hasil yang ditampilkan meliputi:
   - **Hasil Prediksi**
   - **Confidence**
   - **Nama File**
   - **Status Klasifikasi**

## Catatan

- file **model.h5** dan **class_names.txt** berada pada folder yang sama dengan **app.py**.
- Program hanya dapat dijalankan pada perangkat yang telah terinstal Python beserta library yang dibutuhkan.
