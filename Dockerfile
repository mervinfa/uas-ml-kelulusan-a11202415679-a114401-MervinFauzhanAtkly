# Menggunakan base image Python versi ringan
FROM python:3.9-slim

# Menentukan direktori kerja di dalam kontainer
WORKDIR /app

# Menyalin file requirements terlebih dahulu untuk efisiensi caching Docker
COPY requirements.txt .

# Menginstal semua library yang dibutuhkan
RUN pip install --no-cache-dir -r requirements.txt

# Menyalin seluruh file proyek ke dalam kontainer
COPY . .

# Membuka port 8000 agar bisa diakses dari luar kontainer
EXPOSE 8000

# Perintah default untuk menyalakan server FastAPI saat kontainer berjalan
CMD ["uvicorn", "api_fastapi:app", "--host", "0.0.0.0", "--port", "8000"]