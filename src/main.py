import os
import shutil
import sys

from copy_static import copy_static
from textnode import TextNode, TextType
from generate_page import generate_pages_recursive


def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    if os.path.exists("docs"):
        shutil.rmtree("docs")

    copy_static("static", "docs")

    generate_pages_recursive(
        "content",
        "template.html",
        "docs",
        basepath
    )



if __name__ == "__main__":
    main()
