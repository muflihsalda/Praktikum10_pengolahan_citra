import streamlit as st
import cv2
import numpy as np
from PIL import Image
import time
import io

# Judul Aplikasi sesuai template Modul (Halaman 18)
st.set_page_config(page_title='Edge Detection App', layout='wide')
st.title('Aplikasi Deteksi Tepi: Sobel & Canny')

# Sidebar untuk Kontrol Parameter (Halaman 19)
st.sidebar.header('Parameter Kontrol')
method = st.sidebar.selectbox('Pilih Metode', ['Sobel', 'Canny', 'Keduanya'])

# Inisialisasi Parameter
if method in ['Sobel', 'Keduanya']:
    st.sidebar.subheader('Parameter Sobel')
    sobel_ksize = st.sidebar.slider('Ukuran Kernel', 1, 7, 3, step=2)
    sobel_thresh = st.sidebar.slider('Ambang Batas Sobel', 0, 255, 50)

if method in ['Canny', 'Keduanya']:
    st.sidebar.subheader('Parameter Canny')
    sigma = st.sidebar.slider('Sigma (Gaussian)', 0.1, 3.0, 1.4, 0.1)
    low_t = st.sidebar.slider('Low Threshold', 10, 150, 50)
    high_t = st.sidebar.slider('High Threshold', 50, 300, 150)

# Upload Gambar (Halaman 19)
uploaded_file = st.file_uploader("Unggah Gambar Medis (JPG, PNG)", type=['jpg', 'jpeg', 'png'])

if uploaded_file:
    # Memuat Gambar
    image = np.array(Image.open(uploaded_file))
    if len(image.shape) > 2:
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    else:
        gray = image
    
    col1, col2 = st.columns(2)
    with col1:
        st.image(image, caption='Gambar Asli', use_column_width=True)

    # Wadah untuk hasil proses
    results = {}

    # --- PROSES SOBEL ---
    if method in ['Sobel', 'Keduanya']:
        start_time = time.perf_counter()
        # Preprocessing Gaussian
        blur = cv2.GaussianBlur(gray, (3,3), 0)
        sx = cv2.Sobel(blur, cv2.CV_64F, 1, 0, ksize=sobel_ksize)
        sy = cv2.Sobel(blur, cv2.CV_64F, 0, 1, ksize=sobel_ksize)
        mag = np.sqrt(sx**2 + sy**2)
        mag = np.uint8(np.clip(mag, 0, 255))
        _, thresh = cv2.threshold(mag, sobel_thresh, 255, cv2.THRESH_BINARY)
        process_time = (time.perf_counter() - start_time) * 1000
        results['Sobel'] = (thresh, process_time)

    # --- PROSES CANNY ---
    if method in ['Canny', 'Keduanya']:
        start_time = time.perf_counter()
        k = int(6 * sigma + 1)
        if k % 2 == 0: k += 1
        blur_c = cv2.GaussianBlur(gray, (k, k), sigma)
        edges = cv2.Canny(blur_c, low_t, high_t)
        process_time = (time.perf_counter() - start_time) * 1000
        results['Canny'] = (edges, process_time)

    # Tampilkan Hasil & Statistik (Halaman 19)
    with col2:
        for name, (img_res, p_time) in results.items():
            st.image(img_res, caption=f'Hasil {name}', use_column_width=True)
            
            # Hitung Statistik (Halaman 18)
            edge_pixels = np.sum(img_res > 0)
            total_pixels = img_res.size
            density = (edge_pixels / total_pixels) * 100
            
            st.write(f"**Statistik {name}:**")
            st.write(f"- Jumlah Piksel Tepi: {edge_pixels}")
            st.write(f"- Waktu Proses: {p_time:.2f} ms")
            st.write(f"- Densitas Tepi: {density:.2f}%")
            
            # Tombol Simpan (Halaman 18)
            result_img = Image.fromarray(img_res)
            buf = io.BytesIO()
            result_img.save(buf, format="PNG")
            st.download_button(label=f"Unduh Hasil {name}", data=buf.getvalue(), file_name=f"{name}_result.png")

    st.success('Deteksi tepi selesai!')