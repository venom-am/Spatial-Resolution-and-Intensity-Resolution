def dequantize_image(q_img, bits):
    levels = 2 ** bits
    step = 255 // (levels - 1) if levels > 1 else 255

    img = []
    for row in q_img:
        new_row = []
        for q in row:
            new_row.append(q * step)
        img.append(new_row)
    return img


def decode_image(encoded_file, output_file):
    with open(encoded_file, 'rb') as f:
        data = f.read()

    header = data[0]
    pixel_data = data[1:]

    spatial_choice = (header >> 2) & 0b11
    intensity_choice = header & 0b11

    spatial_map = {0: 100, 1: 200, 2: 400, 3: 800}
    intensity_map = {0: 1, 1: 2, 2: 4, 3: 8}

    size = spatial_map[spatial_choice]
    bits = intensity_map[intensity_choice]

    q_img = []
    idx = 0
    for i in range(size):
        row = []
        for j in range(size):
            row.append(pixel_data[idx])
            idx += 1
        q_img.append(row)

    img = dequantize_image(q_img, bits)

    with open(output_file, 'w') as f:
        for row in img:
            f.write(" ".join(map(str, row)) + "\n")

    print("Decoding complete. Reconstructed image saved as", output_file)


if __name__ == "__main__":
    decode_image(
        encoded_file="encoded.bin",
        output_file="reconstructed_image.txt"
    )
