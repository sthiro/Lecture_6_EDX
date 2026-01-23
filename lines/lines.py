# implement a program that expects exactly one command-line argument, the name (or path) of a Python file,
# outputs the number of lines of code in that file,
# excluding comments and blank lines.
# if the specified file’s name does not end in .py, or if the specified file does not exist, the program should instead exit via sys.exit

import sys

def main():

    if len(sys.argv) > 2:  # Only accepts
        sys.exit("Too many command-line arguments")
    elif len(sys.argv) == 1:
        sys.exit("Too few command-line arguments")


    file_name = sys.argv[1]
    lines = lines_counter(file_name)
    print(lines)


def lines_counter(file_name):
    try:

        if not file_name.endswith(".py"): # Checks whether python file or not
            sys.exit("Not a Python file")

        with open(file_name, "r") as file: # Open file

            count = 0
            lines = file.readlines() # Read all line including blank space as \n
            striped_lines = [x.lstrip() for x in lines] # Converts blank space \n into empty string ""

            for line in striped_lines:
                if line == "" or line.startswith("#"):
                    continue

                count += 1

        return count

    except FileNotFoundError:
        sys.exit("File does not exist")

main()