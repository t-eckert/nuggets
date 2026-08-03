import argparse
import os

parser = argparse.ArgumentParser()
parser.add_argument("file")


def main(filename):
    try:
        os.stat(filename)
    except os.error:
        print(f"File {filename} not found")

    with open(filename, "r") as f:
        instructions = f.read()

    print(instructions)


if __name__ == "__main__":
    args = parser.parse_args()
    filename = args.file
    main(filename)
