import cv2

image = cv2.imread('logo_vaa.png', cv2.IMREAD_COLOR)

cv2.imshow('Logo VAA', image)
cv2.waitKey(0)
cv2.destroyAllWindows()