import os

from block_markdown import markdown_to_html_node, extract_title


def generate_page(
    from_path: str, 
    template_path: str, 
    dest_path: str,
    basepath: str
    ):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r", encoding="utf-8") as file:
        markdown = file.read()

    with open(template_path, "r", encoding="utf-8") as file:
        template = file.read()

    html_node = markdown_to_html_node(markdown)
    html = html_node.to_html()
    title = extract_title(markdown)

    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", html)

    template = template.replace('href="/', f'href="{basepath}')
    template = template.replace('src="/', f'src="{basepath}')

    dest_dir = os.path.dirname(dest_path)
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as file:
        file.write(template)

def generate_pages_recursive(
    dir_path_content: str,
    template_path: str,
    dest_dir_path: str,
    basepath: str
):
    for item in os.listdir(dir_path_content):
        src_path = os.path.join(dir_path_content, item)
        dest_path = os.path.join(dest_dir_path, item)
        
        if os.path.isfile(src_path):
            if item.endswith(".md"):
                dest_path = os.path.splitext(dest_path)[0] + ".html"
                generate_page(
                    src_path,
                    template_path,
                    dest_path,
                    basepath
                )

        elif os.path.isdir(src_path):
            generate_pages_recursive(
                src_path,
                template_path,
                dest_path,
                basepath
            )