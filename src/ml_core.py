from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline

def get_model_pipeline(scaler):
    # Menggunakan KNN sebagai model terbaik (False Positive terendah)
    # Parameter n_neighbors=7 didapat dari hasil tuning GridSearchCV
    model = KNeighborsClassifier(n_neighbors=7)
    return Pipeline([('scaler', scaler), ('model', model)])