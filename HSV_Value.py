import cv2
import numpy as np


image = cv2.imread("image.jpeg")

hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

value_channel = hsv_image[:, :, 2]

brightness = int(input("enter the Brightness: "))

value_channel = np.clip(value_channel + brightness, 0, 255)

hsv_image[:, :, 2] = value_channel

bgr_image = cv2.cvtColor(hsv_image, cv2.COLOR_HSV2BGR)


cv2.imshow("Original Image", image)
cv2.imshow("rotated Image", bgr_image)

cv2.waitKey(0)
cv2.destroyAllWindows()