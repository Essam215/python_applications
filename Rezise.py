import cv2

image = cv2.imread("image.jpeg")

resized_image = cv2.resize(image, None, 0.5, 0.5)



cv2.imshow("Original Image", image)
cv2.imshow("Transilation Image", transilation_image)

cv2.waitKey(0)
cv2.destroyAllWindows()