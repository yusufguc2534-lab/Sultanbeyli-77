"""Ana klasörden çalıştırın: python model/train.py"""
import duckdb
from sklearn.base import clone
from sklearn.metrics import classification_report, confusion_matrix, f1_score
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split

from common import HEDEF, KATEGORIK, SAYISAL, MODELLER, pipeline_kur

con = duckdb.connect("DATA/nova_dbt/dev.duckdb")
# mart_model_features bir view olduğu için ham CSV yolu dbt klasörüne göredir
con.execute("SET file_search_path='DATA/nova_dbt'")
df = con.execute("select * from mart_model_features order by student_id").df()
con.close()
df.columns = df.columns.str.lower()  # DuckDB ham CSV'deki büyük harfleri koruyabiliyor

df[KATEGORIK] = df[KATEGORIK].astype(str)
X, y = df[KATEGORIK + SAYISAL], df[HEDEF]

# Verinin %20'si en sondaki sınav için ayrılır
X_egitim, X_test, y_egitim, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

skorlar = {}
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
for ad, model in MODELLER.items():
    s = cross_val_score(pipeline_kur(clone(model)), X_egitim, y_egitim,
                        cv=cv, scoring="f1_macro")
    skorlar[ad] = s.mean()
    print(f"{ad}: makro F1 = {s.mean():.3f}")

en_iyi = max(skorlar, key=skorlar.get)
pipe = pipeline_kur(clone(MODELLER[en_iyi])).fit(X_egitim, y_egitim)
tahmin = pipe.predict(X_test)

print(f"\nSeçilen model: {en_iyi}")
print(f"Test makro F1: {f1_score(y_test, tahmin, average='macro'):.3f}\n")
print(classification_report(y_test, tahmin))
print("Karmaşıklık matrisi (satır: gerçek, sütun: tahmin)")
print(list(pipe.classes_))
print(confusion_matrix(y_test, tahmin, labels=pipe.classes_))

# Uygulama bu dosyayı okur
df.to_csv("model/features.csv", index=False)
with open("model/secilen_model.txt", "w", encoding="utf-8") as f:
    f.write(en_iyi)
