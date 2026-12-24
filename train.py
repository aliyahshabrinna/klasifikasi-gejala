# %% 1. Muat dan bersihkan data
import json, joblib, numpy as np, pandas as pd, matplotlib
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.naive_bayes import BernoulliNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, ConfusionMatrixDisplay

raw = pd.read_csv("Training.csv")
df = raw.loc[:, ~raw.columns.str.startswith("Unnamed")]
df = df.drop_duplicates().reset_index(drop=True)
df["prognosis"] = df["prognosis"].str.strip()
X, y = df.drop(columns="prognosis"), df["prognosis"]
info = dict(baris_awal=len(raw), baris_unik=len(df), gejala=X.shape[1], kelas=y.nunique(), kosong=int(X.isna().sum().sum()))
print(info)

# %% 2. Bagi data latih dan uji (setelah duplikat dihapus)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

# Uji ketahanan: sekitar separuh gejala tiap data uji dihilangkan
rng = np.random.default_rng(42)
Xhalf = Xte * (rng.random(Xte.shape) < 0.5)

# %% 3. Latih dan bandingkan dua model
models = {"Bernoulli Naive Bayes": BernoulliNB(),
          "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42)}
cv = StratifiedKFold(5, shuffle=True, random_state=42)
results = {}
for name, m in models.items():
    s = cross_val_score(m, Xtr, ytr, cv=cv)
    m.fit(Xtr, ytr)
    pred = m.predict(Xte)
    p, r, f, _ = precision_recall_fscore_support(yte, pred, average="macro", zero_division=0)
    results[name] = dict(cv=s.mean(), accuracy=accuracy_score(yte, pred), precision=p, recall=r, f1=f,
                         gejala_separuh=accuracy_score(yte, m.predict(Xhalf)))
print(pd.DataFrame(results).T.round(3))

# %% 4. Pilih model (berdasarkan cross-validation pada data latih), simpan
best = max(results, key=lambda n: results[n]["cv"])
ConfusionMatrixDisplay.from_estimator(models[best], Xte, yte, include_values=False, xticks_rotation=90)
plt.gcf().set_size_inches(12, 12); plt.tight_layout(); plt.savefig("confusion_matrix.png", dpi=110)
joblib.dump(dict(model=models[best], name=best, symptoms=list(X.columns)), "model.joblib")
json.dump(dict(info=info, results=results, best=best, latih=len(Xtr), uji=len(Xte)), open("metrics.json", "w"), indent=2)
print("Model terpilih:", best)
