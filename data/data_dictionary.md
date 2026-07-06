# Data Dictionary: Predict Students' Dropout and Academic Success

Dataset ini memuat 36 fitur prediktor dan 1 label target yang merangkum data demografi, latar belakang sosial-ekonomi, data makroekonomi, dan performa akademik mahasiswa. Berikut adalah penjelasan lengkap untuk seluruh kolom di dalam dataset:

### 1. Label Target (Status Kelulusan)
* **Target**: Status akhir mahasiswa (Kondisi Asli: "Dropout", "Enrolled", "Graduate"). Setelah diproses, kelas "Enrolled" dihapus. "Dropout" diubah menjadi `0` dan "Graduate" diubah menjadi `1`.

### 2. Latar Belakang & Data Demografi (11 Fitur)
* **Marital status**: Status pernikahan mahasiswa (1 = single, 2 = married, 3 = widower, 4 = divorced, 5 = facto union, 6 = legally separated).
* **Nacionality**: Kewarganegaraan mahasiswa.
* **Gender**: Jenis kelamin mahasiswa (1 = Laki-laki, 0 = Perempuan).
* **Age at enrollment**: Umur mahasiswa pada saat pertama kali mendaftar.
* **International**: Apakah mahasiswa merupakan mahasiswa internasional (1 = Ya, 0 = Tidak).
* **Previous qualification**: Tingkat pendidikan terakhir sebelum masuk universitas (misal: pendidikan menengah, sarjana, dll).
* **Previous qualification (grade)**: Nilai dari pendidikan terakhir yang ditempuh sebelumnya.
* **Mother's qualification**: Tingkat pendidikan ibu.
* **Father's qualification**: Tingkat pendidikan ayah.
* **Mother's occupation**: Bidang pekerjaan ibu.
* **Father's occupation**: Bidang pekerjaan ayah.

### 3. Jalur Masuk & Pendaftaran (4 Fitur)
* **Application mode**: Jalur pendaftaran masuk ke universitas.
* **Application order**: Urutan prioritas pilihan program studi saat mendaftar (antara 0 hingga 9).
* **Course**: Program studi yang diambil.
* **Daytime/evening attendance**: Waktu perkuliahan yang diambil (1 = Kelas Siang/Pagi, 0 = Kelas Malam).

### 4. Data Sosial-Ekonomi & Bantuan (5 Fitur)
* **Displaced**: Status apakah mahasiswa adalah perantau/pindah dari kota asal (1 = Ya, 0 = Tidak).
* **Educational special needs**: Apakah mahasiswa memiliki kebutuhan pendidikan khusus (1 = Ya, 0 = Tidak).
* **Debtor**: Apakah mahasiswa memiliki utang/tanggungan finansial ke kampus (1 = Ya, 0 = Tidak).
* **Tuition fees up to date**: Status kelancaran pembayaran uang kuliah/SPP (1 = Lancar, 0 = Menunggak).
* **Scholarship holder**: Status apakah mahasiswa menerima beasiswa (1 = Ya, 0 = Tidak).

### 5. Data Makroekonomi (3 Fitur)
* **Unemployment rate**: Tingkat pengangguran nasional pada saat itu.
* **Inflation rate**: Tingkat inflasi nasional pada saat itu.
* **GDP**: Produk Domestik Bruto (PDB) nasional pada saat itu.

### 6. Performa Akademik Semester 1 (6 Fitur)
* **Curricular units 1st sem (credited)**: Jumlah SKS yang diakui di semester 1.
* **Curricular units 1st sem (enrolled)**: Jumlah mata kuliah yang diambil di semester 1.
* **Curricular units 1st sem (evaluations)**: Jumlah ujian/evaluasi yang diikuti di semester 1.
* **Curricular units 1st sem (approved)**: Jumlah mata kuliah yang berhasil lulus di semester 1.
* **Curricular units 1st sem (grade)**: Nilai rata-rata (IP) mahasiswa di semester 1 (skala 0 - 20).
* **Curricular units 1st sem (without evaluations)**: Jumlah mata kuliah tanpa ujian di semester 1.

### 7. Performa Akademik Semester 2 (6 Fitur)
* **Curricular units 2nd sem (credited)**: Jumlah SKS yang diakui di semester 2.
* **Curricular units 2nd sem (enrolled)**: Jumlah mata kuliah yang diambil di semester 2.
* **Curricular units 2nd sem (evaluations)**: Jumlah ujian/evaluasi yang diikuti di semester 2.
* **Curricular units 2nd sem (approved)**: Jumlah mata kuliah yang berhasil lulus di semester 2.
* **Curricular units 2nd sem (grade)**: Nilai rata-rata (IP) mahasiswa di semester 2 (skala 0 - 20).
* **Curricular units 2nd sem (without evaluations)**: Jumlah mata kuliah tanpa ujian di semester 2.