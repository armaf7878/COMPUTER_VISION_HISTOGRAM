import cv2
import matplotlib.pyplot as plt

img = cv2.imread('BaboonRGB.tif') 

b, g, r = cv2.split(img)

b_hist = cv2.calcHist([b], [0], None, [256], [0, 256])
g_hist = cv2.calcHist([g], [0], None, [256], [0, 256])
r_hist = cv2.calcHist([r], [0], None, [256], [0, 256])


b_eq = cv2.equalizeHist(b)
g_eq = cv2.equalizeHist(g)
r_eq = cv2.equalizeHist(r)


equalized_color = cv2.merge((b_eq, g_eq, r_eq))

fig, axs = plt.subplots(2, 4, figsize=(12, 8))

axs[0, 0].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
axs[0, 0].set_title("Ảnh gốc")
axs[0, 0].axis("off")

axs[0, 1].plot(b_hist, color='blue') 
axs[0, 1].set_title("Histogram blue") 
axs[0, 1].set_xlim([0, 256]) 
axs[0, 1].set_xlabel("") 
axs[0, 1].set_ylabel("") 

axs[0, 2].plot(g_hist, color='green') 
axs[0, 2].set_title("Histogram green") 
axs[0, 2].set_xlim([0, 256]) 
axs[0, 2].set_xlabel("") 
axs[0, 2].set_ylabel("") 


axs[0, 3].plot(r_hist, color='red') 
axs[0, 3].set_title("Histogram red") 
axs[0, 3].set_xlim([0, 256]) 
axs[0, 3].set_xlabel("") 
axs[0, 3].set_ylabel("") 

axs[1, 0].imshow(cv2.cvtColor(equalized_color, cv2.COLOR_BGR2RGB))
axs[1, 0].set_title("Ảnh mơi sau cân bằng")
axs[1, 0].axis("off")

axs[1, 1].plot(b_eq, color='blue') 
axs[1, 1].set_title("Histogram blue") 
axs[1, 1].set_xlim([0, 256]) 
axs[1, 1].set_xlabel("") 
axs[1, 1].set_ylabel("") 

axs[1, 2].plot(g_eq, color='green') 
axs[1, 2].set_title("Histogram green") 
axs[1, 2].set_xlim([0, 256]) 
axs[1, 2].set_xlabel("") 
axs[1, 2].set_ylabel("") 


axs[1, 3].plot(r_eq, color='red') 
axs[1, 3].set_title("Histogram red") 
axs[1, 3].set_xlim([0, 256]) 
axs[1, 3].set_xlabel("") 
axs[1, 3].set_ylabel("") 


# Hiển thị ảnh
cv2.destroyAllWindows()
plt.show()