from PIL import Image, ImageOps
import sys

def main():
    try: 
        if len(sys.argv) < 3:
            sys.exit("Too few command-line arguments")
        elif len(sys.argv) > 3:
            sys.exit("Too many command-line arguments") 

        input_file = sys.argv[1]
        output_file = sys.argv[2]
        input_extension = input_file.split(".")[1]
        output_extension = output_file.split(".")[1]

        if not input_extension == output_extension: sys.exit("Input and output have different extensions")

        add_shirt(input_file, output_file)

    except IndexError:
        sys.exit("Invalid input")

def add_shirt(input_file, output_file):
    try: 
        shirt = Image.open("shirt.png") 
        before_img = Image.open(input_file)

        shirt_size = shirt.size # 600, 600
        new_image = ImageOps.fit(before_img,shirt_size)
        # resized_img = before_img.resize(shirt_size)
        #
        new_image.paste(shirt, shirt)
        new_image.save(output_file)

    except FileNotFoundError:
        sys.exit("Input does not exist")

main()
