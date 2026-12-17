# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding
Perusahaan Edutech sangat bergantung pada sumber daya manusia (SDM) yang berkualitas tinggi, seperti pengajar, pengembang kurikulum, hingga talenta teknologi (*Software Engineer*/*Data Scientist*) untuk memberikan layanan pendidikan terbaik. Tingginya tingkat perputaran karyawan (*employee turnover/attrition*) dapat mengganggu kelancaran operasional perusahaan, menurunkan kualitas produk pembelajaran, serta memicu lonjakan biaya untuk proses rekrutmen dan *onboarding* karyawan baru. Mempertahankan talenta terbaik adalah kunci krusial untuk menjaga stabilitas dan pertumbuhan bisnis perusahaan Edutech di pasar yang kompetitif.

### Permasalahan Bisnis
Berikut adalah permasalahan bisnis yang diselesaikan melalui proyek ini:
1. **Membengkaknya Biaya Operasional HR:** Kerugian waktu dan finansial yang signifikan akibat keluarnya karyawan secara tidak terduga.
2. **Ketiadaan Sistem Peringatan Dini (*Early Warning System*):** Departemen HR kesulitan mendeteksi karyawan yang memiliki indikasi atau probabilitas tinggi untuk mengundurkan diri (*resign*) dalam waktu dekat.
3. **Inefisiensi Program Retensi:** Program retensi karyawan (seperti bonus, kenaikan gaji, atau konseling) menjadi kurang efektif dan boros anggaran karena tidak disasarkan secara spesifik pada karyawan yang benar-benar berisiko keluar.

### Cakupan Proyek
Proyek ini mencakup beberapa tahapan utama:
1. **Eksplorasi & Prapemrosesan Data (EDA):** Menganalisis karakteristik data HR, menangani *missing values*, dan mengidentifikasi masalah ketidakseimbangan kelas (*imbalanced data*).
2. **Pemodelan Machine Learning:** Melatih dan mengevaluasi algoritma klasifikasi (*Logistic Regression*, *Random Forest*, *XGBoost*, dan *SVM*) untuk memprediksi target `Attrition`.
3. **Evaluasi Berbasis Kelas Minoritas:** Membandingkan performa model menggunakan metrik *Precision*, *Recall*, dan *F1-Score*, bukan sekadar *Accuracy*, mengingat sifat data yang tidak seimbang.
4. **Pengembangan Business Dashboard:** Membangun *dashboard* interaktif menggunakan **Looker Studio** untuk memvisualisasikan faktor-faktor pendorong *attrition* bagi para pemangku kepentingan.

### Persiapan
Sumber data: Dataset HR Analytics Perusahaan (`employee_data.csv`) yang mencakup data demografi, riwayat pekerjaan, dan status *attrition* karyawan. Dataset mentah terdiri dari 1.470 baris dan 35 kolom. Setelah penghapusan 412 *missing values* pada kolom `Attrition`, tersisa 1.058 baris data valid, dengan data pengujian sebanyak 212 baris yang memiliki rasio kelas tidak seimbang (173 *Retained* vs 39 *Attrition*).

Setup environment:

```bash
# Clone repositori ini
git clone [https://github.com/rianarifiya/submission-penerapan-data-science.git](https://github.com/rianarifiya/submission-penerapan-data-science.git)
cd submission-penerapan-data-science

# Instalasi library yang dibutuhkan
pip install -r requirements.txt
```

## Business Dashboard
*Business Dashboard* dibuat menggunakan **Looker Studio** dengan pendekatan visual yang bersih dan minimalis untuk audiens profesional (Departemen HR dan Manajemen Eksekutif). Dashboard ini menyajikan:
- **Filter Interaktif:** *Drop-down* berdasarkan `Department` dan `OverTime`.
- **KPI Scorecard:** Ringkasan metrik utama berupa *Total Employees*, *Total Attrition*, *Attrition Rate*, *Avg Monthly Income*, dan *Avg Age*.
- **Visualisasi Faktor Attrition:**
  - *Attrition Rate by Department* & *Attrition Rate by Job Role* (*Bar chart*).
  - *Impact of OverTime* terhadap tingkat *attrition* (*Column chart*).
  - *Avg Monthly Income by Attrition Status* (*Column chart*).
  - *Attrition Rate by Job Satisfaction* (*Column chart*).
  - *Employee Distribution by Age Group & Attrition* (*Stacked column chart*).

Link Dashboard: [Employee Attrition Business Dashboard (Looker Studio)](MASUKKAN_LINK_PUBLIK_LOOKER_STUDIO_DI_SINI)

![Employee Attrition Business Dashboard](dashboard-attrition.jpg)

## Conclusion
Berdasarkan eksperimen pemodelan *Machine Learning* yang telah dilakukan, dapat ditarik konklusi sebagai berikut:
1. Kondisi dataset sangat tidak seimbang (pada data uji terdapat 173 kelas *Retained* berbanding 39 kelas *Attrition*).
2. **Logistic Regression** terpilih sebagai model prediktif terbaik di antara model lainnya karena memberikan keseimbangan paling optimal dengan **F1-Score tertinggi (0.3265)** untuk memprediksi kelas minoritas.
3. Model *Logistic Regression* memiliki tingkat **Precision sebesar 80.0%**. Artinya, jika model memprediksi seorang karyawan akan keluar, akurasi tebakan tersebut sangat tinggi (8 dari 10 prediksi adalah benar), sehingga tingkat *false positive* sangat minim.
4. Meskipun memiliki *Precision* yang sangat baik, kelemahan seluruh model saat ini berada pada tingkat **Recall (20.5%)** yang masih rendah. Hal ini menandakan model masih kesulitan mendeteksi seluruh populasi karyawan yang berpotensi *resign* akibat kurangnya representasi sampel data minoritas.

## Rekomendasi Action Items (Optional)
Berangkat dari konklusi di atas, berikut adalah rekomendasi tindakan yang dapat diambil perusahaan guna menyelesaikan permasalahan bisnis:

- **Action Item 1: Terapkan Intervensi Retensi yang Tepat Sasaran**  
  Departemen HR dapat segera menggunakan hasil prediksi *Logistic Regression* untuk melakukan intervensi (seperti sesi konseling *1-on-1*, peninjauan beban lembur, atau negosiasi insentif) kepada karyawan yang telah diidentifikasi berisiko tinggi. Dengan tingkat *Precision* 80%, alokasi waktu dan dana retensi ini akan menjadi sangat efisien dan meminimalisir salah sasaran.

- **Action Item 2: Optimalisasi Model dengan Pendekatan *Imbalanced Learning***  
  Tim Data/IT perlu melakukan iterasi model lanjutan dengan menerapkan teknik penyeimbangan data pada tahap prapemrosesan (misalnya menggunakan *SMOTE* untuk menciptakan data sintetis kelas minoritas) atau menambahkan *class weight* pada parameter model. Hal ini diwajibkan untuk menaikkan nilai *Recall* sehingga tidak ada lagi karyawan potensial keluar yang luput dari pendeteksian sistem (*false negative*).
