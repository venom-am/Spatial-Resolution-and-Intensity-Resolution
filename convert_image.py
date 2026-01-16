from PIL import Image   

def convert(image_path, output_txt):
    ima = Image.open(image_path).convert("L")  
    wid, hei = ima.size
    pix = ima.load()

    with open(output_txt, 'w') as f:
        for y in range(hei):
            row = []
            for x in range(wid):
                row.append(str(pix[x, y]))
            f.write(" ".join(row) + "\n")

    print("conversion done , new file namw is ", output_txt)


if __name__ == "__main__":
    convert("input.png", "input_image.txt")
