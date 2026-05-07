# Praktikum10_pengolahan_citra

# Analisis Deteksi Tepi: Perbandingan Sobel dan Canny pada Citra Medis
Proyek ini isinya laporan lengkap praktikum Pengolahan Citra Digital (Pertemuan 10). Di sini saya ngerjain dari dasar banget (bikin rumus manual) sampai jadi aplikasi web.

1. Tugas 1: Bikin Sobel dari Nol (Scratch)
Di tugas pertama ini, aku bikin fungsi konvolusi sendiri pake NumPy buat nyari garis tepi sesuai matriks operator Sobel.

Hasilnya:
Nilai RMSE Magnitude (Manual vs OpenCV) yang didapat adalah 0.8680.

Analisis: Nilai ini menunjukkan akurasi yang sangat tinggi. Perbedaan tipis (di bawah 1.0) terjadi karena perbedaan optimasi tipe data float dan pembulatan piksel antara kode manual dengan fungsi cv2.Sobel.

Output Gambar:

<img width="1365" height="722" alt="image" src="https://github.com/user-attachments/assets/397aaecd-3edd-4f5d-9360-d494620f0b4c" />


2. Tugas 2: Eksperimen Parameter Canny
Aku menguji algoritma Canny pada 3 gambar medis: Retina, Sel Darah, dan Histopatologi untuk melihat pengaruh Sigma dan Threshold.

Analisis Singkat:

Sigma: Makin besar nilainya, gambar makin halus (blur), efektif buat ngilangin bising tapi detail kecil bisa hilang.

Threshold: Kombinasi Low dan High Threshold nentuin seberapa tajam garis tepi yang mau diambil.

Output Heat Map (Jumlah Piksel Tepi):

<img width="798" height="667" alt="image" src="https://github.com/user-attachments/assets/5940c058-66ec-4c95-bf72-efdbaf75c0f2" />

<img width="789" height="664" alt="image" src="https://github.com/user-attachments/assets/c95ccf7d-37ed-4e50-9bc9-450c755829dd" />

<img width="798" height="673" alt="image" src="https://github.com/user-attachments/assets/c8fa01e3-28b1-4f06-92ac-3507638f9b96" />


3. Tugas 3: Aplikasi Web Deteksi Tepi
Bikin aplikasi interaktif pake Streamlit supaya proses deteksi tepi bisa dilakukan lebih gampang dan fleksibel.

Fitur Aplikasinya:

Pilih metode (Sobel/Canny).

Slider buat atur parameter (Kernel, Sigma, Threshold).

Muncul statistik: Jumlah piksel tepi, waktu proses (ms), dan densitas tepi.

Tombol unduh buat simpan hasil deteksi.

Tampilan Aplikasi:

<img width="1352" height="719" alt="image" src="https://github.com/user-attachments/assets/fdac61e6-3461-4883-a51b-e9cc431bdcc4" />

Hasil statistik sobel


<img width="573" height="553" alt="image" src="https://github.com/user-attachments/assets/f36174aa-4e51-40da-89e4-44912786b8dd" />

Hasil statistic cany


<img width="557" height="595" alt="image" src="https://github.com/user-attachments/assets/7b3eee03-b570-4cf7-b9bf-00c5f0f2d779" />


