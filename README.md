# Sistem Cerdas Prediksi Kelulusan Mahasiswa

Proyek ini adalah Sistem Pendukung Keputusan akademik berbasis *Machine Learning* menggunakan algoritma **K-Nearest Neighbors (KNN)**. Sistem ini dirancang untuk memprediksi potensi kelulusan atau *dropout* mahasiswa berdasarkan data akademik dan demografi.

Aplikasi ini mengimplementasikan arsitektur *microservice* sederhana dengan memisahkan Backend (API) dan Frontend (UI), serta dikonfigurasi khusus dalam *Light Mode* untuk kenyamanan visual antarmuka pengguna.

---

## Persyaratan Sistem & Instalasi
* Python 3.8 atau lebih baru.

Buka terminal di direktori proyek ini dan instal semua dependensi yang dibutuhkan dengan menjalankan perintah berikut:
`pip install -r requirements.txt`

---

## Arahan Menjalankan Aplikasi

Aplikasi ini membutuhkan **Backend (API)** untuk menyala terlebih dahulu. Setelah itu, Anda bisa memilih untuk membuka **Frontend (UI)** menggunakan Streamlit atau Gradio.

### Tahap 1: Nyalakan Backend API (Wajib)
Buka terminal utama Anda dan jalankan perintah ini untuk menyalakan server FastAPI:
`python -m uvicorn api_fastapi:app --reload`

> **Dokumentasi API:** Setelah server menyala, Anda dapat mengakses di browser melalui `http://127.0.0.1:8000/docs`.

### Tahap 2: Nyalakan Frontend UI (Pilih Salah Satu)
Buka **terminal baru** (biarkan terminal backend di Tahap 1 tetap menyala), lalu ketikkan salah satu perintah di bawah ini:

**▶️ Opsi A: Menggunakan Streamlit (Mode Dashboard)**
Sangat cocok untuk visualisasi laporan dan interaksi pengguna akhir. Jalankan perintah berikut untuk menyalakan aplikasi dan memaksanya berada dalam Mode Terang (Light Mode):
`streamlit run app_streamlit.py --theme.base="light"`
*(Aplikasi akan otomatis terbuka di browser Anda).*

**▶️ Opsi B: Menggunakan Gradio (Mode Demo Cepat)**
Sangat cocok untuk pengujian *input-output* model secara instan.
`python app_gradio.py`
*(Akses URL lokal yang muncul di terminal, biasanya `http://127.0.0.1:7860`).*

---

## Struktur File Utama
* **`api_fastapi.py`:** Bertugas memuat model Machine Learning (`.joblib`) dan melayani *request* prediksi melalui REST API.
* **`app_streamlit.py`:** Antarmuka UI menggunakan Streamlit.
* **`app_gradio.py`:** Antarmuka UI menggunakan Gradio.
* **Model ML:** K-Nearest Neighbors (KNN) yang telah dioptimasi menggunakan *Stratified 5-Fold Cross Validation*.

---

Panduan Pengujian Menggunakan Docker Container
Membangun Image Proyek:

Bash
docker build -t ews-udinus-app .
Menjalankan Container:

Bash
docker run -d -p 8000:8000 -p 8501:8501 --name kontainer-ews ews-udinus-app

📂 Pemetaan Struktur Berkas Sentral
    api_fastapi.py     -> Server sentral Backend REST API (Tempat validasi tipe data Pydantic).
    app_streamlit.py   -> Frontend UI utama ( Dilengkapi Tab Formulir & Tab Grafik Analitik).
    app_gradio.py      -> Frontend UI alternatif untuk demonstrasi input-output cepat.
    models/            -> Folder penyimpanan berkas biner .joblib hasil pembekuan Soal No 4.
    requirements.txt   -> Daftar dependensi library (Sudah mencakup requests, matplotlib, dan seaborn).
    Dockerfile         -> Berkas konfigurasi otomatisasi containerisasi Docker.

## Informasi Pengembang
* **Pengembang          :** Mervin Fauzhan Atkly
* **Program Studi       :** Teknik Informatika
* **NIM                 :** A11.2024.15679

