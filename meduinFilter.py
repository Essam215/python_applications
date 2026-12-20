import cv2

image = cv2.imread("medium_filter.jpeg")

filtered_image = cv2.medianBlur(image, 9)

cv2.imshow("Original Image", image)
cv2.imshow("Filtered Image", filtered_image)

cv2.waitKey(0)
cv2.destroyAllWindows()