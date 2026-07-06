# ============================================================================
# 🐳 DOCKERFILE OPTIMIZED - INTEGRASI SYSTEM BACKEND & FRONTEND GRAPH
# ============================================================================

# 1. Menggunakan base image Python resmi versi ringan (slim) agar ukuran container kecil
FROM python:3.9-slim

# 2. Menetapkan direktori kerja utama di dalam kontainer virtual
WORKDIR /app

# 3. Menginstal dependensi sistem operasi yang dibutuhkan oleh Matplotlib & Seaborn
# Catatan: Library grafik memerlukan compiler C++ dasar agar rendering diagram di Docker aman
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 4. Menyalin file requirements.txt terlebih dahulu ke dalam kontainer
# (Strategi Docker Caching: Agar jika kode berubah, Docker tidak perlu re-download library dari awal)
COPY requirements.txt .

# 5. Menginstal semua library Python (FastAPI, Streamlit, Matplotlib, Seaborn, dll)
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# 6. Menyalin seluruh source code proyek kelompok Anda ke dalam kontainer
COPY . .

# 7. Membuka Port 8000 (Jalur komunikasi API) & Port 8501 (Jalur UI Streamlit)
EXPOSE 8000
EXPOSE 8501

# 8. Perintah default saat container dinyalakan: Langsung menghidupkan Backend FastAPI
CMD ["uvicorn", "api_fastapi:app", "--host", "0.0.0.0", "--port", "8000"]