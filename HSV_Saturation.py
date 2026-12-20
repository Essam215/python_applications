import cv2
import numpy as np

image = cv2.imread("image.jpeg")

hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

saturation_channel = hsv_image[:, :, 1]

multiplier = float(input("Enter the multiplier Value: "))

saturation_channel = np.clip(saturation_channel * multiplier, 0, 255)

hsv_image[:, :, 1] = saturation_channel

bgr_image = cv2.cvtColor(hsv_image, cv2.COLOR_HSV2BGR)

cv2.imshow("Original Image", image)
cv2.imshow("rotated Image", bgr_image)

cv2.waitKey(0)
cv2.destroyAllWindows()