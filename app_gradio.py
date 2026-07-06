import gradio as gr
import requests

# URL Endpoint API sesuai file api_fastapi.py kamu
API_URL = "http://localhost:8000/predict"

def prediksi_via_api(admission, age, scholarship, debtor, tuition, sem1_enrolled, sem1_grade, sem2_grade):
    # 1. Konversi nilai dropdown menjadi integer 0 atau 1
    val_scholarship = 1 if scholarship == "Menerima Beasiswa" else 0
    val_debtor = 1 if debtor == "Ya" else 0
    val_tuition = 1 if tuition == "Lunas / Lancar" else 0
    
    # 2. PERBAIKAN: Payload disamakan 100% kuncinya dengan class StudentData di FastAPI
    payload = {
        "curricular_units_1st_grade": float(sem1_grade),
        "curricular_units_1st_enrolled": int(sem1_enrolled),
        "scholarship_holder": int(val_scholarship),
        "debtor": int(val_debtor),
        "tuition_fees": int(val_tuition),
        "age_at_enrollment": int(age),
        "curricular_units_2nd_grade": float(sem2_grade),
        "admission_grade": float(admission)
    }
    
    try:
        response = requests.post(API_URL, json=payload)
        
        if response.status_code == 200:
            hasil = response.json()
            pred = hasil.get("prediksi", "Unknown")
            
            if pred == "Dropout" or pred == 0:
                return "🚨 RISIKO TINGGI: Mahasiswa terindikasi berisiko DROPOUT. Harap segera jadwalkan konseling akademik."
            else:
                return "🎓 STATUS AMAN: Mahasiswa terindikasi GRADUATE (Lulus Tepat Waktu)."
        else:
            return f"❌ Respons Eror dari Server Backend FastAPI: Error {response.status_code}\nDetail: {response.text}"
    except Exception as e:
        return f"❌ Hubungan Terputus: Pastikan Server FastAPI aktif di port 8000. Kode Kendala: {e}"

# ANTARMUKA GRADIO MODULAR TABULAR
with gr.Blocks(title="Kelulusan Mahasiswa - Gradio Client") as demo:
    gr.Markdown("# Early Warning System (Gradio Client UI)")
    gr.Markdown("Aplikasi Frontend Gradio terhubung secara asinkronus dengan **Backend Server FastAPI**.")
    
    with gr.Tab("Analisis Individu (Form Input)"):
        with gr.Row():
            with gr.Column():
                admission = gr.Number(label="Rata-rata Nilai Ujian Masuk (Admission Grade)", value=120.5)
                age = gr.Number(label="Usia saat Mendaftar", value=19)
                sem1_enrolled = gr.Number(label="Jumlah SKS Semester 1 (Enrolled)", value=6)
                sem1_grade = gr.Number(label="Rata-rata Nilai Semester 1 (Skala 0-20)", value=14.5)
            with gr.Column():
                scholarship = gr.Dropdown(label="Status Beasiswa", choices=["Tidak Menerima", "Menerima Beasiswa"], value="Tidak Menerima")
                debtor = gr.Dropdown(label="Memiliki Hutang Sebelumnya?", choices=["Tidak", "Ya"], value="Tidak")
                tuition = gr.Dropdown(label="Status SPP", choices=["Menunggak", "Lunas / Lancar"], value="Menunggak")
                
                # PERBAIKAN: Mengganti SKS Diakui menjadi Nilai Semester 2
                sem2_grade = gr.Number(label="Rata-rata Nilai Semester 2 (Skala 0-20)", value=15.0)
                
        btn_individu = gr.Button("🚀 Tembak REST API Backend", variant="primary")
        output_individu = gr.Textbox(label="Status Keputusan Balasan Dari Server FastAPI:", lines=2)
        
        # Urutan komponen di inputs HARUS SAMA PERSIS dengan urutan argumen di fungsi prediksi_via_api
        btn_individu.click(
            fn=prediksi_via_api, 
            inputs=[admission, age, scholarship, debtor, tuition, sem1_enrolled, sem1_grade, sem2_grade], 
            outputs=output_individu
        )

if __name__ == "__main__":
    demo.launch()
