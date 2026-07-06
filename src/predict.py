import joblib
import pandas as pd

def load_and_predict(input_data):
    # Load pipeline model (Scaler + KNN)
    pipeline = joblib.load('models/best_student_graduation_model.joblib')
    
    # Lakukan prediksi
    prediksi = pipeline.predict(input_data)
    
    # (Opsional) Mengembalikan probabilitas jika ingin ditampilkan di UI
    probabilitas = pipeline.predict_proba(input_data)
    
    return prediksi, probabilitas