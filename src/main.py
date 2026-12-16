import os
import shutil

from copy_static import copy_static
from textnode import TextNode, TextType


def main():
    if os.path.exists("public"):
        shutil.rmtree("public")

    copy_static("static", "public")


if __name__ == "__main__":
    main()
