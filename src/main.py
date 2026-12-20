import os
import shutil

from copy_static import copy_static
from textnode import TextNode, TextType
from generate_page import generate_pages_recursive


def main():
    if os.path.exists("public"):
        shutil.rmtree("public")

    copy_static("static", "public")

    generate_pages_recursive(
        "content",
        "template.html",
        "public"
    )



if __name__ == "__main__":
    main()
