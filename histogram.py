import cv2
import matplotlib.pyplot as plt

image = cv2.imread('BaboonRGB.tif', 0)
histogram = cv2.calcHist([image], [0], None, [256], [0, 256])
fig, axs = plt.subplots(1, 2, figsize=(12, 5))

# Hiển thị ảnh gốc 
axs[0].imshow(image, cmap='gray') 
axs[0].set_title("Ảnh gốc") 
axs[0].axis("off")

# Hiển thị histogram ảnh xám 
axs[1].plot(histogram, color='blue') 
axs[1].set_title("Histogram ảnh gốc") 
axs[1].set_xlim([0, 256]) 
axs[1].set_xlabel("Mức xám (0-255)") 
axs[1].set_ylabel("Số pixel")

plt.show()