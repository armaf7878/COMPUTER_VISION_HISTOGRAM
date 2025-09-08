import cv2

image = cv2.imread('logo_vaa.png')
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imwrite('logo_vaa_gray.png', gray_image)