"""Eğitim ve uygulamanın ortak kullandığı kod."""
from sklearn.compose import make_column_transformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

HEDEF = "overall_impact"
KATEGORIK = ["gender", "academic_level", "primary_platform", "device_type",
             "late_night_usage", "social_comparison_frequency"]
SAYISAL = ["age", "daily_usage_hours", "weekend_extra_hours",
           "sleep_duration_hours", "sleep_quality_score"]

# class_weight="balanced": az görülen sınıflara (olumsuz) daha fazla ağırlık verir
MODELLER = {
    "Lojistik Regresyon": LogisticRegression(max_iter=2000, class_weight="balanced"),
    "Random Forest": RandomForestClassifier(
        n_estimators=200, min_samples_leaf=5, class_weight="balanced", random_state=42),
}


def pipeline_kur(model):
    hazirlik = make_column_transformer(
        (OneHotEncoder(handle_unknown="ignore"), KATEGORIK),  # metni sayıya çevirir
        (StandardScaler(), SAYISAL),                          # ölçekleri eşitler
    )
    return make_pipeline(hazirlik, model)
