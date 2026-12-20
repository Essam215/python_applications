def rle_decoding(data):
    decoded = ''
    count = ''
    
    for char in data:
        if char.isdigit():
            count += char 
        else:
            decoded += char * int(count)
            count = ''
    
    return decoded


encoded_data = '6A1F2D'
decoded_data = rle_decoding(encoded_data)

print("Decoded Data :", decoded_data)