# Proyek Akhir: Menyelesaikan Permasalahan Human Resources pada Perusahaan Jaya Jaya Maju

## Business Understanding
Jaya Jaya Maju merupakan perusahaan yang memiliki lebih dari 1.000 karyawan yang tersebar di berbagai departemen di seluruh negeri. Meskipun perusahaan telah berkembang cukup pesat, manajemen masih menghadapi kendala dalam mengelola SDM, terutama tingginya tingkat *attrition* (rasio jumlah karyawan yang keluar dibandingkan total karyawan keseluruhan) yang mencapai lebih dari 10%. Tingkat *attrition* yang tinggi berpotensi menghambat produktivitas operasional, menurunkan kualitas kerja tim, serta meningkatkan biaya rekrutmen dan *onboarding* karyawan baru.

### Permasalahan Bisnis
Berikut adalah permasalahan bisnis yang diselesaikan melalui proyek ini:
1. **Tingginya Tingkat *Attrition*:** Perusahaan perlu mengetahui faktor-faktor utama yang mendorong karyawan mengundurkan diri dari Jaya Jaya Maju.
2. **Identifikasi Karakteristik Karyawan Berisiko:** Departemen HR membutuhkan gambaran karakteristik umum karyawan yang memiliki kecenderungan lebih tinggi untuk mengalami *attrition*.
3. **Ketiadaan Dashboard Pemantauan HR:** Manajemen memerlukan *business dashboard* yang memudahkan pemantauan metrik SDM dan faktor *attrition* secara ringkas dan berbasis data.

### Cakupan Proyek
Proyek ini mencakup beberapa tahapan utama:
1. **Eksplorasi & Prapemrosesan Data (EDA):** Mengidentifikasi kualitas data, menangani *missing values*, dan melakukan agregasi data untuk menemukan pola serta faktor pendorong *attrition*.
2. **Pemodelan Machine Learning:** Melatih dan mengevaluasi algoritma klasifikasi (*Logistic Regression*, *Random Forest*, *XGBoost*, dan *SVM*) untuk memprediksi target `Attrition`.
3. **Evaluasi Model:** Membandingkan performa model dengan fokus pada metrik kelas minoritas (*Precision*, *Recall*, dan *F1-Score*).
4. **Pengembangan Business Dashboard:** Membangun *dashboard* interaktif menggunakan **Looker Studio** untuk memvisualisasikan metrik utama dan faktor *attrition* bagi departemen HR.

### Persiapan
**Sumber data:**  
Dataset HR Analytics Jaya Jaya Maju (`employee_data.csv`) terdiri dari **1.470 baris** dan **35 kolom**. Setelah penghapusan `412` *missing values* pada kolom `Attrition`, tersisa **1.058 baris data valid**.  
* Tautan dataset: `https://github.com/dicodingacademy/dicoding_dataset/blob/main/employee/employee_data.csv`
* Cara mengakses: Buka tautan tersebut, unduh file `employee_data.csv`, lalu letakkan di dalam folder utama proyek sejajar dengan `notebook.ipynb`.

**Setup environment:**

Setup Environment - Anaconda
```bash
conda create --name main-ds python=3.9
conda activate main-ds
pip install -r requirements.txt
```

Setup Environment - Shell/Terminal
```bash
pip install pipenv
pipenv install
pipenv shell
pip install -r requirements.txt
```

## Business Dashboard
*Business Dashboard* dibuat menggunakan **Looker Studio** untuk membantu departemen HR dan manajemen Jaya Jaya Maju memantau kondisi *attrition* karyawan. Dashboard ini dilengkapi dengan:
- **Filter Interaktif:** *Drop-down* berdasarkan `Department` dan `OverTime`.
- **KPI Scorecard:** Menampilkan *Total Employees*, *Total Attrition*, *Attrition Rate*, *Avg Monthly Income*, dan *Avg Age*.
- **Visualisasi Faktor Attrition:**
  - *Attrition Rate by Department* & *Attrition Rate by Job Role*.
  - *Impact of OverTime* terhadap tingkat *attrition*.
  - *Avg Monthly Income by Attrition Status*.
  - *Attrition Rate by Job Satisfaction*.
  - *Employee Distribution by Age Group & Attrition*.

**Link Dashboard (Looker Studio):**  
`https://datastudio.google.com/s/mXOI5Dbp24o`  


![Employee Attrition Business Dashboard](riana_sk-dicoding-dashboard.jpg)

## Conclusion
Berdasarkan hasil agregasi data, visualisasi, dan eksperimen pemodelan pada dataset Jaya Jaya Maju, diperoleh kesimpulan sebagai berikut:
1. **Faktor Utama Penyebab Attrition:**
   - **Lembur (`OverTime`):** Karyawan yang bekerja lembur memiliki *attrition rate* yang jauh lebih tinggi dibandingkan karyawan yang tidak lembur. *(Lengkapi dengan angka % hasil agregasi notebook kamu).*
   - **Peran & Departemen (`JobRole` & `Department`):** Peran pekerjaan tertentu (seperti *Sales Representative* / *Laboratory Technician*) menunjukkan tingkat keluar yang lebih tinggi dibanding peran lainnya. *(Sesuaikan dengan urutan tertinggi dari hasil agregasi di notebook kamu).*
   - **Pendapatan (`MonthlyIncome`) & Kepuasan Kerja (`JobSatisfaction`):** Karyawan yang mengalami *attrition* cenderung memiliki rata-rata pendapatan bulanan dan tingkat kepuasan kerja yang lebih rendah.
2. **Karakteristik Umum Karyawan Berisiko Tinggi:**
   - Berada pada kelompok usia muda hingga awal karier, bekerja lembur (`OverTime = Yes`), memiliki pendapatan bulanan di bawah rata-rata perusahaan, serta tingkat kepuasan kerja rendah. *(Sesuaikan poin ini dengan angka pasti dari notebook kamu).*
3. **Hasil Pemodelan Prediktif:**
   - Pada data uji (173 *Retained* vs 39 *Attrition*), **Logistic Regression** memberikan keseimbangan terbaik dengan **F1-Score 0.3265** dan **Precision 80.0%** (minim *false positive*), meskipun nilai **Recall (20.5%)** masih perlu ditingkatkan dengan teknik penanganan *imbalanced data* (seperti *SMOTE* atau *class weight*).

## Rekomendasi Action Items
- **Action Item 1: Evaluasi Beban Lembur dan Skema Kompensasi**  
  Departemen HR perlu meninjau kembali beban kerja dan kebijakan lembur pada departemen/posisi dengan *attrition rate* tertinggi, serta melakukan *benchmarking* gaji agar tetap kompetitif bagi talenta dengan pendapatan di bawah rata-rata.
- **Action Item 2: Program Retensi Proaktif & Konseling *1-on-1***  
  Lakukan sesi evaluasi berkala (*1-on-1*) khusus untuk kelompok karyawan yang memiliki profil risiko tinggi (pekerja lembur, usia muda, kepuasan kerja rendah, dan terdeteksi berisiko oleh model) untuk mengidentifikasi masalah lebih dini.
- **Action Item 3: Peningkatan Model Prediktif (*Imbalanced Learning*)**  
  Tim Data/IT dapat melakukan iterasi lanjutan menggunakan teknik penyeimbangan data seperti *SMOTE* atau penyesuaian `class_weight` untuk meningkatkan nilai *Recall* agar lebih sedikit karyawan berisiko *resign* yang luput dari deteksi sistem.
