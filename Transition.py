import cv2
import numpy as np
import imutils 

image = cv2.imread("image.jpeg")

rows, cols = image.shape[:2]

t_x = 200
t_y = 50

transilation_matrix = np.float32([[1, 0, t_x], [0, 1, t_y]])

transilation_image = cv2.wrapAffine(image, transilation_matrix, (cols, rows))


cv2.imshow("Original Image", image)
cv2.imshow("Transilation Image", transilation_image)

cv2.waitKey(0)
cv2.destroyAllWindows()


# or 

trans_image = imutils.translate(image=image, x= 30, y= 30)