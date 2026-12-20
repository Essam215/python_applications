import cv2


gray_Image = cv2.imread("image.jpeg", cv2.IMREAD_GRAYSCALE)
rgb_Image = cv2.cvtColor(gray_Image, cv2.COLOR_GRAY2RGB)

rgb_Image[:, :, 0] = 0
rgb_Image[:, :, 2] = 0

bgr_Image = cv2.cvtColor(rgb_Image, cv2.COLOR_RGB2BGR)
cv2.imshow("Original Image", gray_Image)
cv2.imshow("BGR Image", bgr_Image)

cv2.waitKey(0)
cv2.destroyAllWindows()