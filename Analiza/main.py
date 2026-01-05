import numpy as np
import matplotlib.pyplot as plt

from load_image import load_remote_image
from histogram import plot_histograms
from quality_assessment import assess_quality
from enhance_image import enhance_image

URL = "https://upload.wikimedia.org/wikipedia/commons/3/3f/Fronalpstock_big.jpg"

img = load_remote_image(URL)
img_arr = np.array(img)

hist = plot_histograms(img_arr)
score = assess_quality(hist)

print(f"Oszacowana jakość zdjęcia: {score:.2f}")

if score < 0.6:
    improved = enhance_image(img_arr)
    plt.imshow(improved)
    plt.title("Poprawione zdjęcie (CLAHE)")
    plt.axis("off")
    plt.show()