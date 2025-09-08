import cv2
import matplotlib.pyplot as plt

img = cv2.imread('BaboonRGB.tif', 0) 

hist = cv2.calcHist([img], [0], None, [256], [0, 256])
equalized = cv2.equalizeHist(img)
hist_equalized = cv2.calcHist([equalized], [0], None, [256], [0, 256])
fig, axs = plt.subplots(2, 2, figsize=(12, 8)) 


axs[0, 0].imshow(img, cmap='gray') 
axs[0, 0].set_title("Ảnh gốc") 
axs[0, 0].axis("off") 
# Histogram gốc 
axs[0, 1].plot(hist, color='blue') 
axs[0, 1].set_title("Histogram ảnh gốc") 
axs[0, 1].set_xlim([0, 256]) 
axs[0, 1].set_xlabel("") 
axs[0, 1].set_ylabel("") 
# Ảnh sau cân bằng histogram 
axs[1, 0].imshow(equalized, cmap='gray') 
axs[1, 0].set_title("Ảnh sau cân bằng histogram") 
axs[1, 0].axis("off") 
# Histogram sau cân bằng 
axs[1, 1].plot(hist_equalized, color='blue') 
axs[1, 1].set_title("Histogram sau cân bằng") 
axs[1, 1].set_xlim([0, 256]) 
axs[1, 1].set_xlabel("") 
axs[1, 1].set_ylabel("") 

 

image = cv2.cvtColor(equalized, cv2.COLOR_GRAY2BGR)
cv2.imshow('MONKEY COLOR', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
plt.show()