import pandas as pd
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE

def get_processed_data(file_path):
    df = pd.read_csv(file_path, sep=';')
    # Filter data Enrolled
    df = df[df['Target'] != 'Enrolled']
    
    # 8 Fitur
    fitur_pilihan = [
        'Curricular units 1st sem (grade)', 
        'Curricular units 1st sem (enrolled)', 
        'Scholarship holder', 
        'Debtor',
        'Tuition fees up to date',
        'Age at enrollment',
        'Curricular units 2nd sem (grade)',
        'Admission grade'
    ]
    X = df[fitur_pilihan]
    
    # Encoding target
    y = df['Target'].replace({'Dropout': 0, 'Graduate': 1}).astype(int)
    
    # PERBAIKAN: Lakukan SMOTE langsung pada data asli, TANPA di-scale terlebih dahulu
    smote = SMOTE(random_state=42)
    X_resampled, y_resampled = smote.fit_resample(X, y)
    
    # Buat scaler kosong untuk diserahkan dan "diajari" di dalam Pipeline nanti
    scaler = StandardScaler()
    
    return X_resampled, y_resampled, scaler