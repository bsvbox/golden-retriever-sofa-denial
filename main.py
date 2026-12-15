"""Write the entry image to /output/entry.png (stdlib only, no network).

The cartoon itself (1024x1024 PNG, under the 1 MiB gate) ships beside this
file as entry.png; the program only copies it into place so the grader run
needs no imaging library.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
