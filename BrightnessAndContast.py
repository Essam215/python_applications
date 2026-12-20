import cv2

image = cv2.imread("image.jpeg")

adjusted_Image = cv2.convertScaleAbs(image, beta=50, alpha=2)

cv2.imshow("Original Image", image)
cv2.imshow("adjusted Image", adjusted_Image)

cv2.waitKey(0)
cv2.destroyAllWindows()