import cv2
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

# =================================================================
# 4.3 Implementasi Sobel Manual (Halaman 11)
# =================================================================
def convolve2d_manual(image, kernel):
    h, w = image.shape
    kh, kw = kernel.shape
    pad = kh // 2
    # Padding untuk border handling sesuai petunjuk modul [cite: 76, 243]
    padded = np.pad(image, pad, mode='reflect')
    
    output = np.zeros_like(image, dtype=np.float64)
    for y in range(h):
        for x in range(w):
            window = padded[y:y+kh, x:x+kw]
            output[y, x] = np.sum(window * kernel)
    return output

def sobel_from_scratch(image_path):
    # Load dan konversi gambar [cite: 218, 252]
    img = np.array(Image.open(image_path).convert('L'), dtype=np.float64)
    
    # Definisi kernel Sobel Gx dan Gy secara manual [cite: 61, 220, 253]
    Kx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=np.float64)
    Ky = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=np.float64)
    
    # Konvolusi [cite: 256]
    gx = convolve2d_manual(img, Kx)
    gy = convolve2d_manual(img, Ky)
    
    # Hitung magnitude dan arah [cite: 86, 221, 259]
    magnitude = np.sqrt(gx**2 + gy**2)
    angle = np.arctan2(gy, gx) * (180 / np.pi) # Konversi ke derajat
    
    # Thresholding (threshold = 50) [cite: 42, 262]
    result = np.where(magnitude > 50, 255, 0).astype(np.uint8)
    
    return gx, gy, magnitude, angle, result

# =================================================================
# Perbandingan dengan OpenCV & Hitung RMSE (Halaman 15)
# =================================================================
def compare_with_opencv(image_path):
    # Load gambar via OpenCV untuk ground truth [cite: 269]
    gray = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE).astype(float)
    
    # OpenCV Sobel [cite: 271, 272]
    gx_cv = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    gy_cv = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    mag_cv = np.sqrt(gx_cv**2 + gy_cv**2)
    
    # Manual Sobel
    gx_m, gy_m, mag_m, _, _ = sobel_from_scratch(image_path)
    
    # TODO: Hitung RMSE antara mag_cv dan mag_m 
    rmse = np.sqrt(np.mean((mag_cv - mag_m)**2))
    print(f"\nRMSE Magnitude (Manual vs OpenCV): {rmse:.4f}")
    
    return mag_cv, mag_m

# =================================================================
# Main Program & Visualisasi (Halaman 15)
# =================================================================
if __name__ == "__main__":
    # GANTI PATH INI sesuai dengan file gambar di laptop kamu
    IMAGE_PATH = 'dataset/retina_sample.jpg' 
    
    # Jalankan perhitungan Sobel
    gx, gy, mag, ang, res = sobel_from_scratch(IMAGE_PATH)
    
    # Jalankan Perbandingan & Cetak RMSE ke Terminal
    compare_with_opencv(IMAGE_PATH)
    
    # Visualisasi Lengkap (6 Subplot sesuai Tugas 1) 
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    
    # Subplot 1: Gambar Asli (Tampilan Grayscale)
    axes[0, 0].imshow(cv2.cvtColor(cv2.imread(IMAGE_PATH), cv2.COLOR_BGR2RGB))
    axes[0, 0].set_title('Original Color')
    
    # Subplot 2 & 3: Gradien X dan Y
    axes[0, 1].imshow(np.abs(gx), cmap='gray'); axes[0, 1].set_title('Sobel X (Gx)')
    axes[0, 2].imshow(np.abs(gy), cmap='gray'); axes[0, 2].set_title('Sobel Y (Gy)')
    
    # Subplot 4: Magnitude
    axes[1, 0].imshow(mag, cmap='gray'); axes[1, 0].set_title('Sobel Magnitude')
    
    # Subplot 5: Direction Map
    axes[1, 1].imshow(ang, cmap='hsv'); axes[1, 1].set_title('Direction Map')
    
    # Subplot 6: Hasil Akhir Thresholding
    axes[1, 2].imshow(res, cmap='gray'); axes[1, 2].set_title('Sobel Thresholded (50)')
    
    plt.tight_layout()
    plt.show()