from PIL import Image

def matrix_to_image(input_txt, output_image):
    with open(input_txt, 'r') as f:
        lines = f.readlines()

    matrix = []
    for line in lines:
        row = list(map(int, line.strip().split()))
        matrix.append(row)

    height = len(matrix)
    width = len(matrix[0])

    img = Image.new("L", (width, height)) 
    pixels = img.load()

    for y in range(height):
        for x in range(width):
            pixels[x, y] = matrix[y][x]

    img.save(output_image)
    print("Image reconstructed and saved as", output_image)


if __name__ == "__main__":
    matrix_to_image("reconstructed_image.txt", "reconstructed.png")
