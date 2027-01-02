import sys
from pathlib import Path

import pandas as pd
import streamlit as st
from sklearn.base import clone

MODEL_KLASORU = Path(__file__).resolve().parent.parent / "model"
sys.path.append(str(MODEL_KLASORU))
from common import HEDEF, KATEGORIK, SAYISAL, MODELLER, pipeline_kur


@st.cache_resource  # model yalnızca ilk açılışta eğitilir
def modeli_yukle():
    df = pd.read_csv(MODEL_KLASORU / "features.csv")
    df[KATEGORIK] = df[KATEGORIK].astype(str)
    ad = (MODEL_KLASORU / "secilen_model.txt").read_text(encoding="utf-8").strip()
    pipe = pipeline_kur(clone(MODELLER[ad])).fit(df[KATEGORIK + SAYISAL], df[HEDEF])
    return df, pipe


df, pipe = modeli_yukle()

st.title("Sosyal Medya Etkisi Tahmini")
st.caption("Ders projesi: sonuçlar tıbbi veya psikolojik değerlendirme değildir.")

etiketler = {
    "gender": "Cinsiyet", "academic_level": "Eğitim seviyesi",
    "primary_platform": "Ana platform", "device_type": "Cihaz",
    "late_night_usage": "Gece kullanımı",
    "social_comparison_frequency": "Sosyal karşılaştırma sıklığı",
    "age": "Yaş", "daily_usage_hours": "Günlük kullanım (saat)",
    "weekend_extra_hours": "Hafta sonu ek saat",
    "sleep_duration_hours": "Uyku süresi (saat)",
    "sleep_quality_score": "Uyku kalitesi puanı",
}

with st.form("tahmin"):
    girdi = {}
    for s in KATEGORIK:
        girdi[s] = st.selectbox(etiketler[s], sorted(df[s].unique()))
    for s in SAYISAL:
        tam = pd.api.types.is_integer_dtype(df[s])
        tip = int if tam else float
        girdi[s] = st.slider(etiketler[s], tip(df[s].min()), tip(df[s].max()),
                             tip(df[s].median()))
    gonder = st.form_submit_button("Tahmin et")

if gonder:
    X = pd.DataFrame([girdi])
    adlar = {"beneficial": "Olumlu", "neutral": "Nötr", "negative": "Olumsuz"}
    st.subheader(f"Tahmin: {adlar[pipe.predict(X)[0]]}")
    olasilik = pd.Series(pipe.predict_proba(X)[0],
                         index=[adlar[c] for c in pipe.classes_])
    st.bar_chart(olasilik)
