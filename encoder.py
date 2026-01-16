def read_image_matrix(filename):
    image = []
    with open(filename, 'r') as f:
        for line in f:
            row = list(map(int, line.strip().split()))
            image.append(row)
    return image


def crop_to_square(img):
    h = len(img)
    w = len(img[0])
    size = min(h, w)
    start_row = (h - size) // 2
    start_col = (w - size) // 2

    square = []
    for i in range(start_row, start_row + size):
        square.append(img[i][start_col:start_col + size])
    return square


def resize_image(img, new_size):
    old_size = len(img)
    result = [[0 for _ in range(new_size)] for _ in range(new_size)]

    for i in range(new_size):
        for j in range(new_size):
            src_i = int(i * old_size / new_size)
            src_j = int(j * old_size / new_size)
            result[i][j] = img[src_i][src_j]
    return result


def quantize_image(img, bits):
    levels = 2 ** bits
    step = 256 // levels

    q_img = []
    for row in img:
        q_row = []
        for pixel in row:
            q = pixel // step
            if q >= levels:
                q = levels - 1
            q_row.append(q)
        q_img.append(q_row)
    return q_img


def encode_image(input_file, output_file):
    
    img = read_image_matrix(input_file)

    
    img = crop_to_square(img)

   
    print("Select Spatial Resolution:")
    print("1. 100 x 100")
    print("2. 200 x 200")
    print("3. 400 x 400")
    print("4. 800 x 800")

    s_choice = int(input("Enter your choice (1-4): "))

    spatial_map = {1: 100, 2: 200, 3: 400, 4: 800}
    spatial_index = s_choice - 1   
    new_size = spatial_map[s_choice]

    img = resize_image(img, new_size)

 
    print("\nSelect Intensity Resolution (Bit Depth):")
    print("1. 1 bit  (2 gray levels)")
    print("2. 2 bits (4 gray levels)")
    print("3. 4 bits (16 gray levels)")
    print("4. 8 bits (256 gray levels)")

    i_choice = int(input("Enter your choice (1-4): "))

    intensity_map = {1: 1, 2: 2, 3: 4, 4: 8}
    intensity_index = i_choice - 1   
    bits = intensity_map[i_choice]

    img = quantize_image(img, bits)

    header = (spatial_index << 2) | intensity_index

    with open(output_file, 'wb') as f:
        f.write(bytes([header]))
        for row in img:
            for pixel in row:
                f.write(bytes([pixel]))

    print("\nEncoding complete.")
    print("Saved as:", output_file)
    print("Spatial Resolution:", new_size, "x", new_size)
    print("Intensity Resolution:", bits, "bits")


if __name__ == "__main__":
    encode_image("input_image.txt", "encoded.bin")
