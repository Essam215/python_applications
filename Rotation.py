import cv2
import  imutils

image = cv2.imread("medium_filter.jpeg")

rotated_image = imutils.rotate(image, 180)


cv2.imshow("Original Image", image)
cv2.imshow("rotated Image", rotated_image)

cv2.waitKey(0)
cv2.destroyAllWindows()