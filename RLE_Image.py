import cv2

def rle_encoding(data):
    count = 1
    encoding = ''
    prev_pixel = ''
    
    if len(data) == 0:
        return ''
    for pixel in data:
        if pixel != prev_pixel:
            if prev_pixel != '':
                encoding += str(count) + '(' + str(prev_pixel) + ') '
                count = 1
            prev_pixel = pixel
        else:
            count += 1
    encoding += str(count) + '(' + str(prev_pixel) + ') '
    return encoding


image = cv2.imread("image.jpeg", cv2.IMREAD_GRAYSCALE)

data = image.flatten()
print(len(data))

encoded_data = rle_encoding(data)
print(len(encoded_data))
print(encoded_data)