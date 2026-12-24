import json, joblib, pandas as pd
from flask import Flask, render_template, request, send_file
from label import GRUP, GEJALA, PENYAKIT

app = Flask(__name__)
b, M = joblib.load("model.joblib"), json.load(open("metrics.json"))
kolom = b["symptoms"]
nama = {k: v[1:] for k, v in zip(kolom, GEJALA)}
kelompok = {judul: [(k, v[1:]) for k, v in zip(kolom, GEJALA) if v[0] == huruf] for huruf, judul in GRUP.items()}
penyakit = dict(zip(b["model"].classes_, PENYAKIT))


@app.route("/", methods=["GET", "POST"])
def klasifikasi():
    pilih = [k for k in request.form.getlist("g") if k in nama]
    hasil, peringatan = [], None
    if request.method == "POST":
        if len(pilih) < 3:
            peringatan = f"Pilih minimal 3 gejala. Tambahkan {3 - len(pilih)} gejala lagi."
        else:
            x = pd.DataFrame([[int(k in pilih) for k in kolom]], columns=kolom)
            top = pd.Series(b["model"].predict_proba(x)[0], index=b["model"].classes_).nlargest(3)
            hasil = [(penyakit[n], s * 100) for n, s in top.items()]
    return render_template("index.html", hal="klasifikasi", kelompok=kelompok, pilih=pilih,
                           nama=nama, hasil=hasil, peringatan=peringatan)


@app.route("/kinerja")
def kinerja():
    return render_template("index.html", hal="kinerja", M=M, terpakai=b["name"])


@app.route("/tentang")
def tentang():
    return render_template("index.html", hal="tentang", M=M, terpakai=b["name"])


@app.route("/matrix.png")
def matrix():
    return send_file("confusion_matrix.png")


if __name__ == "__main__":
    app.run()
