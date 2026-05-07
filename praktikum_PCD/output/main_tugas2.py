import cv2
import numpy as np
import matplotlib.pyplot as plt
import time
from itertools import product
import os

def canny_parameter_sweep(gray_img, sigmas, low_thresholds, high_thresholds):
    """Melakukan iterasi parameter sesuai instruksi modul hal 16"""
    sweep_results = []
    for sigma, low, high in product(sigmas, low_thresholds, high_thresholds):
        if low >= high: continue # Syarat Canny: High > Low
        
        # 1. Smoothing (Gaussian Blur)
        ksize = int(6 * sigma + 1)
        if ksize % 2 == 0: ksize += 1
        blurred = cv2.GaussianBlur(gray_img, (ksize, ksize), sigma)
        
        # 2. Canny Edge Detection
        edges = cv2.Canny(blurred, low, high)
        edge_count = np.sum(edges > 0)
        
        sweep_results.append({
            'sigma': sigma, 'low': low, 'high': high, 'edge_count': edge_count
        })
    return sweep_results

def plot_heatmap(results, sigma, img_name):
    """Membuat Heat Map jumlah piksel tepi sesuai hal 17"""
    data = [r for r in results if r['sigma'] == sigma]
    lows = sorted(list(set(r['low'] for r in data)))
    highs = sorted(list(set(r['high'] for r in data)))
    
    matrix = np.zeros((len(lows), len(highs)))
    for r in data:
        matrix[lows.index(r['low']), highs.index(r['high'])] = r['edge_count']
    
    plt.figure(figsize=(8, 6))
    plt.imshow(matrix, cmap='hot', interpolation='nearest')
    plt.colorbar(label='Jumlah Piksel Tepi')
    plt.xticks(range(len(highs)), highs)
    plt.yticks(range(len(lows)), lows)
    plt.xlabel('High Threshold')
    plt.ylabel('Low Threshold')
    plt.title(f'Heatmap: {img_name} (Sigma={sigma})')
    plt.tight_layout()
    plt.show()

def compare_performance(gray_img):
    """Menghitung waktu komputasi Sobel vs Canny (Halaman 17)"""
    # Waktu Sobel
    start = time.perf_counter()
    sobelx = cv2.Sobel(gray_img, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(gray_img, cv2.CV_64F, 0, 1, ksize=3)
    _ = np.sqrt(sobelx**2 + sobely**2)
    sobel_time = time.perf_counter() - start

    # Waktu Canny
    start = time.perf_counter()
    _ = cv2.Canny(gray_img, 50, 150)
    canny_time = time.perf_counter() - start
    
    return sobel_time, canny_time

# --- EKSEKUSI TUGAS 2 ---
if __name__ == "__main__":
    # Ganti nama file sesuai dengan file yang kamu download dari Kaggle
    IMAGE_FILES = ['retina_sample.jpg', 'Sel_darah.jpg', 'Histopatologi.png']
    DATASET_DIR = 'dataset/'
    
    # Parameter sesuai petunjuk modul
    SIGMAS = [0.5, 1.4, 2.0]
    LOW_THRESH = [20, 50, 80]
    HIGH_THRESH = [100, 150, 200]

    for filename in IMAGE_FILES:
        path = os.path.join(DATASET_DIR, filename)
        if not os.path.exists(path):
            print(f"File {filename} tidak ditemukan di folder dataset.")
            continue
            
        print(f"\nMemproses: {filename}")
        img_gray = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
        
        # 1. Jalankan Parameter Sweep
        results = canny_parameter_sweep(img_gray, SIGMAS, LOW_THRESH, HIGH_THRESH)
        
        # 2. Tampilkan Heat Map (Gunakan Sigma 1.4 sebagai standar)
        plot_heatmap(results, sigma=1.4, img_name=filename)
        
        # 3. Analisis Kuantitatif Waktu
        t_sobel, t_canny = compare_performance(img_gray)
        print(f"Waktu Komputasi Sobel: {t_sobel:.6f} detik")
        print(f"Waktu Komputasi Canny: {t_canny:.6f} detik")