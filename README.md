# Proyek Akhir: Menyelesaikan Permasalahan Human Resources pada Jaya Jaya Maju

## Business Understanding
Jaya Jaya Maju merupakan perusahaan yang memiliki lebih dari 1.000 karyawan yang tersebar di berbagai departemen di seluruh negeri. Meskipun perusahaan berkembang pesat, departemen HR menghadapi tantangan dalam mengelola sumber daya manusia, terutama tingginya tingkat *attrition* (rasio karyawan yang keluar dibandingkan total karyawan berlabel) yang berada di atas 10%. Tingkat *attrition* yang tinggi berpotensi mengganggu produktivitas operasional serta meningkatkan biaya rekrutmen dan *onboarding* karyawan baru.

### Permasalahan Bisnis
1. **Tingginya Tingkat *Attrition*:** Departemen HR perlu mengidentifikasi faktor-faktor yang berasosiasi dengan tingginya tingkat *attrition* di Jaya Jaya Maju.
2. **Identifikasi Profil Risiko:** Manajemen membutuhkan gambaran karakteristik umum karyawan yang memiliki kecenderungan lebih tinggi untuk mengalami *attrition*.
3. **Ketiadaan Alat Pemantauan HR & Sistem Peringatan Dini:** Perusahaan memerlukan *business dashboard* yang mudah dibaca untuk memantau metrik SDM secara rutin, serta model prediktif untuk memprioritaskan percakapan retensi.

### Cakupan Proyek
Proyek ini mencakup tahapan berikut:
1. **Data Understanding:** Inspeksi struktur data, kualitas data (*missing values*, duplikat, kolom konstan), distribusi target, serta dokumentasi arti kode ordinal.
2. **Exploratory Data Analysis (EDA):** Analisis univariat dan bivariat terhadap `Attrition` menggunakan perhitungan agregasi *attrition rate* dan jumlah (`count`) per kategori serta distribusi fitur numerik.
3. **Data Preparation:** Pembersihan kolom konstan, pemisahan data berlabel dan tanpa label, pembuatan dataset khusus dashboard dengan label ordinal yang mudah dibaca, serta pembagian data latih/uji secara *stratified*.
4. **Business Dashboard:** Pembuatan *dashboard* interaktif menggunakan **Looker Studio** untuk memvisualisasikan KPI utama dan faktor-faktor yang berasosiasi dengan *attrition*.
5. **Modeling & Evaluation:** Pelatihan dan perbandingan model klasifikasi (*Logistic Regression* dan *Random Forest*) menggunakan `Pipeline`, `ColumnTransformer`, dan validasi silang *StratifiedKFold* (5 fold), serta penyimpanan model terpilih dan pembuatan skrip prediksi lokal.

**Tools yang digunakan:** Python (`numpy`, `pandas`, `matplotlib`, `seaborn`, `scikit-learn`, `joblib`), Google Colab/Jupyter, dan Looker Studio.  
**Deliverable proyek:** `notebook.ipynb`, `data/employee_data_cleaned.csv`, `model/attrition_pipeline.joblib`, `prediction.py`, `requirements.txt`, `riana_sk_dicoding-dashboard.png`, dan `README.md`.

**Batasan Data:** Dataset memuat sebagian baris karyawan yang tidak memiliki label pada kolom `Attrition`. Baris tanpa label tersebut tidak diisi `0` dan tidak digunakan dalam perhitungan *attrition rate* maupun pelatihan model agar tidak membiaskan hasil analisis. Rincian jumlahnya dibahas pada bagian *Data Understanding* di `notebook.ipynb` dan pada bagian *Conclusion*.

### Persiapan
**Sumber data:** [Jaya Jaya Maju Employee Data](https://github.com/dicodingacademy/dicoding_dataset/tree/main/employee)  
*(Data dimuat langsung dari URL raw GitHub Dicoding di dalam `notebook.ipynb`.)*

**Setup environment:**
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**Menjalankan notebook:**
```bash
jupyter notebook notebook.ipynb
```

**Menjalankan prediksi (sistem Machine Learning):**
```bash
python prediction.py data/employee_data_cleaned.csv
```

## Business Dashboard
*Business Dashboard* dibuat menggunakan **Looker Studio** untuk membantu departemen HR dan manajemen Jaya Jaya Maju memantau tingkat *attrition* serta mengidentifikasi kelompok karyawan yang perlu diprioritaskan.

- **Filter Interaktif:** Drop-down `Department` dan `OverTime` untuk menyaring seluruh metrik dan grafik secara dinamis (filter `Attrition` sengaja tidak digunakan agar perhitungan *attrition rate* tidak menjadi 0% atau 100%).
- **KPI Scorecard:**
  - *Total Employees*: **1,058** karyawan berlabel
  - *Total Attrition*: **179** karyawan keluar
  - *Attrition Rate*: **16.92%**
  - *Avg Monthly Income*: rata-rata pendapatan bulanan *(tanpa simbol mata uang `$` karena satuan tidak dicantumkan di dataset)*
  - *Avg Age*: rata-rata usia karyawan
- **Visualisasi Faktor Attrition:**
  - *Attrition Rate by JobRole* (*Bar chart* horizontal, seluruh 9 peran ditampilkan dengan label nilai).
  - *Attrition Rate by Department* (*Bar chart* horizontal).
  - *Attrition Rate by OverTime & BusinessTravel* (*Column/Grouped bar chart*).
  - *Attrition Rate by MaritalStatus* (*Column chart*).
  - *Attrition Rate by JobSatisfaction* (*Column chart* berurutan ordinal `1. Low` hingga `4. Very High`).
  - *Attrition Rate by Age Group* (*Column chart* berurutan `< 25` hingga `55+`).

**Link Dashboard (Looker Studio):** [Dashboard Employee Attrition Business Dashboard Jaya Jaya Maju](https://datastudio.google.com/reporting/2a7aed0b-be8f-4aaa-ab52-696543051190)

![Employee Attrition Business Dashboard Jaya Jaya Maju](riana_sk_dicoding-dashboard.png)

## Menjalankan Sistem Machine Learning
**Model terpilih:** **Logistic Regression** (`C=0.1`, `class_weight="balanced"`) dalam satu objek `Pipeline` (`StandardScaler`, `OneHotEncoder`, dan classifier), disimpan di `model/attrition_pipeline.joblib`. Model ini dipilih berdasarkan hasil validasi silang **5-fold StratifiedKFold** pada data latih (`n = 846`) karena unggul di seluruh metrik dibanding *Random Forest* serta koefisiennya lebih mudah dijelaskan kepada HR:

| Model | Best Params | CV F1 | CV Recall | CV PR-AUC | CV ROC-AUC |
|---|---|---:|---:|---:|---:|
| **Logistic Regression** | `{'clf__C': 0.1}` | **0.5340** | **0.7549** | **0.6094** | **0.8197** |
| Random Forest | `{'clf__max_depth': 5, ...}` | 0.4938 | 0.4966 | 0.5110 | 0.7825 |

**Hasil evaluasi pada data uji (`n = 212`, proporsi asli: 176 bertahan & 36 keluar), ambang keputusan 0,5:**

| Metrik (kelas keluar / `Attrition = 1`) | Nilai |
|---|---:|
| Recall | **0.75** |
| Precision | **0.35** |
| F1 | **0.47** |
| ROC-AUC | **0.8223** |
| PR-AUC | **0.5860** |

*Perbandingan train vs test:* ROC-AUC latih `0.8821` vs uji `0.8223` dan PR-AUC latih `0.6938` vs uji `0.5860`, menunjukkan tidak terjadi *overfitting* ekstrem.

**Interpretasi bagi HR:**  
Model berhasil mendeteksi **27 dari 36 karyawan** yang benar-benar keluar (*True Positive*, recall 75%) dan melewatkan **9 karyawan** (*False Negative*). Di sisi lain, dari **78 karyawan** yang diprediksi keluar, **51 di antaranya** sebenarnya bertahan (*False Positive*, precision 35%). Oleh karena itu, skor probabilitas dari model digunakan sebagai **alat prioritas percakapan retensi**, bukan keputusan otomatis.

**Batasan model:**  
- Ukuran data uji relatif kecil (`n = 212`) dengan hanya 36 sampel kelas keluar.
- Sebanyak **412 karyawan tanpa label `Attrition`** tidak masuk dalam pelatihan dan evaluasi.
- Model perlu dievaluasi dan dilatih ulang secara berkala ketika data baru berlabel bertambah.

**Menjalankan prediksi:**
```bash
python prediction.py data/employee_data_cleaned.csv
```
- **Input:** Berkas CSV berisi fitur karyawan dengan nama kolom sesuai dataset awal (kolom `EmployeeId`, `Attrition`, dan kolom konstan akan ditangani otomatis).
- **Output:** `data/prediction_results.csv` berisi `EmployeeId`, `Attrition_Probability`, `Predicted_Attrition`, dan `Risk_Level` (`Tinggi`, `Sedang`, `Rendah`).

## Conclusion
1. **Tingkat Attrition dan Faktor yang Berasosiasi:**  
   Dari **1.058 karyawan** dengan status `Attrition` yang tercatat (di luar 412 baris tanpa label), sebanyak **179 karyawan (16,92%)** keluar, melebihi ambang 10% yang menjadi perhatian perusahaan. Faktor yang paling menonjol berasosiasi dengan *attrition* antara lain:
   - **Lembur (`OverTime`):** Karyawan yang lembur memiliki *attrition rate* **31,92%** dibandingkan **10,79%** pada karyawan yang tidak lembur. Kombinasi `OverTime = Yes` dan `Travel_Frequently` mencapai **44,26%**.
   - **Peran & Departemen (`JobRole` & `Department`):** *Sales Representative* (**43,1%**, `n=58`) dan *Laboratory Technician* (**26,1%**, `n=188`) mencatat *attrition rate* tinggi. Pada tingkat departemen, **Sales** memiliki *attrition rate* tertinggi (**20,69%**, `n=319`), diikuti **Human Resources** (**15,79%**, `n=38`) dan **Research & Development** (**15,26%**, `n=701`).
   - **Status Pernikahan (`MaritalStatus`):** Karyawan berstatus *Single* memiliki *attrition rate* tertinggi (**26,70%**) dibandingkan *Married* (**13,36%**) dan *Divorced* (**9,50%**).
   - **Kepuasan Kerja (`JobSatisfaction`) :** Karyawan dengan keluasan kerja (**1 = Low**) mencatat *attrition rate* tertinggi (**22,44%**, `n=205`), diikuti **High (3)** sebesar **19,50%** (`n=318`), **Medium (2)** sebesar **16,41%** (`n=195`), dan paling rendah pada **Very High (4)** sebesar **11,47%** (`n=340`). 
2. **Profil Karyawan Berisiko Tinggi:**  
   Secara umum, risiko *attrition* lebih tinggi berasosiasi dengan karyawan yang bekerja lembur, sering melakukan perjalanan dinas, berstatus lajang (*Single*), berada pada peran *Sales Representative* atau *Laboratory Technician*, serta kelompok usia muda/kepuasan kerja rendah sesuai temuan agregasi notebook.
3. **Pemanfaatan Model Prediktif:**  
   Model *Logistic Regression* mampu menangkap **75%** (27 dari 36) karyawan yang keluar pada data uji dengan *PR-AUC* **0.5860**, sehingga dapat dimanfaatkan HR bersama *business dashboard* untuk memprioritaskan sesi retensi pada karyawan berisiko tinggi.

## Rekomendasi Action Items
- **Action Item 1: Audit Beban Lembur dan Perjalanan Dinas pada Kelompok Berisiko**  
  Fokuskan evaluasi beban kerja pada karyawan dengan `OverTime = Yes` (*attrition rate* **31,92%**), terutama yang juga `Travel_Frequently` (**44,26%**), serta posisi *Sales Representative* (**43,1%**, `n=58`) dan *Laboratory Technician* (**26,1%**, `n=188`). *Penanggung jawab:* Manajer Departemen & HR Operations. *Indikator keberhasilan:* Penurunan jam lembur berlebih dan *attrition rate* kuartalan pada peran tersebut.
- **Action Item 2: Program Retensi & Evaluasi 1-on-1 Berbasis Prioritas**  
  Jalankan sesi konseling *1-on-1* berkala bagi karyawan dengan profil risiko tinggi (terutama berstatus *Single* dengan *attrition rate* **26,70%**, lembur, dan skor risiko `Tinggi`/`Sedang` dari `prediction.py`). *Penanggung jawab:* HR Business Partner (HRBP). *Indikator keberhasilan:* Persentase karyawan berisiko yang mendapatkan tindak lanjut dan tren penurunan *attrition* di bawah 12%.
