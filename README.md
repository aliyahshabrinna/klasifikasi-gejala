# Klasifikasi Gejala

Prototipe edukasi untuk mengklasifikasikan pola gejala menggunakan machine learning. Aplikasi ini **bukan alat diagnosis medis**.

## Menjalankan aplikasi di Windows

Buka PowerShell di folder proyek. Pertama kali saja, buat virtual environment dan pasang dependensi. Langkah ini menyimpan environment serta file sementara pip di drive D:

```powershell
New-Item -ItemType Directory -Force D:\pip-temp,D:\pip-cache
$env:TEMP = 'D:\pip-temp'
$env:TMP = 'D:\pip-temp'
$env:PIP_CACHE_DIR = 'D:\pip-cache'

py -m venv .venv
& ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt
```

Jika `.venv` sudah ada dan dependensi sudah terpasang, langkah instalasi tersebut tidak perlu diulang.

Model hasil pelatihan (`model.joblib`, `metrics.json`, dan `confusion_matrix.png`) sudah tersedia di folder proyek. Jika model perlu dibuat ulang atau `Training.csv` diperbarui, jalankan:

```powershell
& ".\.venv\Scripts\python.exe" train.py
```

Jalankan server aplikasi:

```powershell
& ".\.venv\Scripts\python.exe" web.py
```

Kemudian buka **http://127.0.0.1:5000** di browser. Biarkan terminal tetap berjalan selama aplikasi digunakan; tekan `Ctrl+C` di terminal untuk menghentikan server.

`templates\index.html` adalah template yang dirender oleh Flask, bukan halaman untuk dibuka langsung dari File Explorer. Gunakan perintah `web.py` di atas agar halaman klasifikasi, kinerja model, dan tentang dapat berfungsi.

> Gunakan interpreter dari `.venv` seperti pada contoh. Perintah `py train.py` dapat memakai Python lain yang tidak memiliki dependensi proyek.

## Deploy gratis ke Render

1. Unggah proyek ke repository GitHub. Jangan unggah folder `.venv`; sudah dikecualikan oleh `.gitignore`.
2. Di Render, pilih **New > Blueprint** lalu hubungkan repository tersebut. Render akan membaca `render.yaml` untuk membangun dan menjalankan aplikasi.
3. Setelah deploy berhasil, buka URL `onrender.com` yang diberikan Render.

Blueprint memasang dependensi dari `requirements.txt` dan menjalankan aplikasi dengan Gunicorn. File model hasil pelatihan dan `Training.csv` harus ada di repository. Layanan gratis dapat tidur setelah tidak aktif; permintaan pertama setelah tidur mungkin memerlukan waktu untuk menyalakan server.

## Google Colab

Buka `Klasifikasi_Gejala.ipynb`, unggah `Training.csv` bila diminta, lalu pilih **Run all**. Cara ini untuk menjalankan notebook; UI web dijalankan secara lokal mengikuti langkah di atas.

## Berkas utama

- `web.py`: server Flask dan rute aplikasi.
- `templates\index.html`: antarmuka web.
- `train.py`: pelatihan dan evaluasi model.
- `Training.csv`: dataset pelatihan.
- `requirements.txt`: dependensi Python.

## Sumber

- Dataset: [Disease Prediction Using Machine Learning (kaushil268)](https://www.kaggle.com/datasets/kaushil268/disease-prediction-using-machine-learning).
- Salinan dataset: [Disease-Prediction-from-Symptoms](https://github.com/anujdutt9/Disease-Prediction-from-Symptoms), `dataset/training_data.csv`.
- Dataset Kaggle mencantumkan lisensi [Database Contents License (DbCL) 1.0](https://opendatacommons.org/licenses/dbcl/1.0/), yang mengharuskan kepatuhan pada [Open Data Commons Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Cantumkan atribusi sumber ini saat membagikan dataset.
- Pustaka: [scikit-learn](https://scikit-learn.org) dan [Flask](https://flask.palletsprojects.com/).
- AI generatif (Claude) digunakan sebagai alat bantu penyusunan kode, laporan, dan slide.
