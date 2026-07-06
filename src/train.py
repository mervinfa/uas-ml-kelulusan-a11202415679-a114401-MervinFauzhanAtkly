import joblib
import os
from src.data_generator import get_processed_data
from src.ml_core import get_model_pipeline

def run_training():
    # Asumsi script ini dipanggil dari root folder project
    data_path = 'data/dataset_kelulusan.csv'
    model_path = 'models/best_student_graduation_model.joblib'
    
    # Pastikan folder models tersedia
    os.makedirs('models', exist_ok=True)

    # Proses Data & Latih Model
    X, y, scaler = get_processed_data(data_path)
    pipeline = get_model_pipeline(scaler)
    pipeline.fit(X, y)
    
    # Simpan Model
    joblib.dump(pipeline, model_path)
    print("✅ Model KNN terbaik berhasil dilatih ulang dan diekspor ke .joblib!")

if __name__ == "__main__":
    run_training()