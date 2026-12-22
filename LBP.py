import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage.feature import local_binary_pattern

# image = cv2.imread("image.jpeg", cv2.IMREAD_GRAYSCALE)

# raduis = 1
# n_points = 8 * raduis

# lbp = local_binary_pattern(image, n_points, raduis, method="uniform")

# lbp_hist, _ = np.histogram(lbp.ravel(), bins= np.arange(0, n_points + 3))

# lbp_hist = lbp_hist.astype(float)
# lbp_hist /= (lbp_hist.sum() + 1e-6)


# fig, axes = plt.subplots(1, 3, figsize= (12, 6))

# axes[0].imshow(image, cmap="gray")
# # axes[0].set_title("Original Image")
# axes[0].axis("off")

# axes[1].imshow(lbp, cmap="gray")
# # axes[1].set_title("Modified Image")
# axes[1].axis("off")


# axes[2].bar(np.arange(0, len(lbp_hist)), lbp_hist, color='red')
# # axes[2].set_title("Local Binary Pattern")
# # axes[2].set_xlabel("LBP Prototype #")
# # axes[2].set_ylabel("% of Pixels")

# plt.show()



# # saturation and value = numpy as np

# # rotate = imutils
# # transition = imutils

# # tv = from skimage.restoration import denoise_tv_chambolle

# # lbp {
# # numpy as np 
# # import matplotlib.pyplot as plt
# # from skimage.feature import local_binary_pattern
# # }

# # wiener {
# # numpy as np
# # scipy.io.wavfile as wavfile
# # from scipy.signal import wiener
# # }


# # import cv2 in all just in case 


# import cv2
# import numpy as np
# import matplotlib.pyplot as plt
# from skimage.feature import local_binary_pattern

image = cv2.imread("image.jpeg", cv2.IMREAD_GRAYSCALE)

raduis = 1
n_points = 8 * raduis

lbp = local_binary_pattern(image, n_points, raduis, method="uniform")

lbp_hist, _ = np.histogram(lbp.ravel(), bins=np.arange(0, n_points + 3))

lbp_hist = lbp_hist.astype(float)

lbp_hist /= (lbp_hist.sum() + 1e-6)

fig, axes = plt.subplots(1, 3, figsize=(12, 6))

axes[0].imshow(image, cmap="gray")
axes[0].axis("off")

axes[1].imshow(lbp, cmap="gray")
axes[1].axis("off")

axes[2].bar(np.arange(0, len(lbp_hist)), lbp_hist, color= 'red')

plt.show()