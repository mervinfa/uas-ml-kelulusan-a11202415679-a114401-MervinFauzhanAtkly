import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os

app = FastAPI(title="EWS Kelulusan Mahasiswa API")

# Path disesuaikan dengan gambar struktur folder UAS kamu
MODEL_PATH = "models/best_student_graduation_model.joblib"

# Load model (Menggunakan try-except agar server tetap bisa menyala meski model belum ada)
try:
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
        print("Model berhasil dimuat!")
    else:
        model = None
        print(f"Warning: Model tidak ditemukan di path {MODEL_PATH}")
except Exception as e:
    model = None
    print(f"Error saat memuat model: {e}")

# Class Pydantic disamakan 100% dengan payload di Streamlit dan Gradio
class StudentData(BaseModel):
    curricular_units_1st_grade: float
    curricular_units_1st_enrolled: int
    scholarship_holder: int
    debtor: int
    tuition_fees: int
    age_at_enrollment: int
    curricular_units_2nd_grade: float
    admission_grade: float

@app.get("/")
def read_root():
    return {"message": "Selamat datang di API EWS Kelulusan Mahasiswa. Akses /docs untuk Swagger UI."}

@app.post("/predict")
def predict_status(data: StudentData):
    if model is None:
        raise HTTPException(status_code=500, detail="Model ML belum tersedia di server. Cek folder models/")
    
    try:
        # 1. Mengubah data dari request menjadi format DataFrame (1 baris)
        input_df = pd.DataFrame([data.dict()])
        
        # 2. PERBAIKAN: Mapping nama kolom agar sesuai dengan hafalan model ML
        rename_map = {
            "curricular_units_1st_grade": "Curricular units 1st sem (grade)",
            "curricular_units_1st_enrolled": "Curricular units 1st sem (enrolled)",
            "scholarship_holder": "Scholarship holder",
            "debtor": "Debtor",
            "tuition_fees": "Tuition fees up to date",
            "age_at_enrollment": "Age at enrollment",
            "curricular_units_2nd_grade": "Curricular units 2nd sem (grade)",
            "admission_grade": "Admission grade"
        }
        
        # Terapkan pergantian nama kolom pada DataFrame
        input_df = input_df.rename(columns=rename_map)
        
        # 3. Prediksi menggunakan model KNN
        # 3. Prediksi menggunakan model KNN
        prediction = model.predict(input_df)
        
        # 4. PERBAIKAN: Konversi hasil prediksi agar mengenali teks "Dropout" atau angka 0
        hasil_tebakan = prediction[0]
        if hasil_tebakan == 0 or hasil_tebakan == "Dropout":
            status = "Dropout"
        else:
            status = "Graduate"
        
        return {"prediksi": status}
        
        
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Terjadi kesalahan saat prediksi: {str(e)}")