import numpy as np
import matplotlib.pyplot as plt

def plot_histograms(image_array):
    colors = ['r', 'g', 'b']
    plt.figure(figsize=(10,6))

    for i, col in enumerate(colors):
        hist, _ = np.histogram(image_array[:,:,i], bins=256, range=(0,255))
        plt.plot(hist, color=col, label=f'Channel {col.upper()}')

    luminance = (0.299*image_array[:,:,0] +
                 0.587*image_array[:,:,1] +
                 0.114*image_array[:,:,2]).astype(int)

    hist_lum, _ = np.histogram(luminance, bins=256, range=(0,255))
    plt.plot(hist_lum, color='black', linestyle='--', label='Luminance')

    plt.legend()
    plt.title("Histogram obrazu")
    plt.xlabel("Poziom jasności")
    plt.ylabel("Liczba pikseli")
    plt.show()

    return hist_lum
