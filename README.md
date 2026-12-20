# Static Site Generator in Python

A command-line tool that turns a folder of Markdown files into a complete static website. The included **Tolkien Fan Club** site shows the result across five pages, with illustrated articles, responsive layouts, and a shared visual theme.

**Python standard library only** · **111 unit tests** · **No database or application server required for hosting**

## Engineering highlights

| Design choice | Why it matters |
| --- | --- |
| Custom Markdown parser | Separates document structure from inline formatting, so a heading and a paragraph can share the same logic for links and emphasis. |
| Tree-based HTML rendering | Models nested elements as parent and leaf nodes. Rendering can be tested independently of Markdown parsing. |
| Recursive site generation | Preserves the content directory structure. Adding an article requires a Markdown file and no new route configuration. |
| Configurable base path | The same source files work at the root of a local server and under a project path such as `/http-server/` on GitHub Pages. |

## Run locally

With Python 3 and a POSIX shell installed, run the following commands.

```sh
git clone https://github.com/MiraiChan/http-server.git
cd http-server
sh main.sh
```

Open [localhost:8888](http://localhost:8888/) to explore the site. Press Ctrl+C to stop the server. Run the script again after editing the source files.

**Every build replaces `docs/`.** Edit Markdown in [content/](content/), styles and images in [static/](static/), and shared markup in [template.html](template.html).

## Follow one article through the code

The [Glorfindel article](content/blog/glorfindel/index.md) is a useful starting point for a code review. It contains a heading, an image, a quotation, and inline emphasis.

1. [Block parsing](src/block_markdown.py) identifies headings, paragraphs, quotes, lists, and fenced code blocks.
2. [Inline parsing](src/inline_markdown.py) breaks text into [typed nodes](src/textnode.py) for bold, italic, code, links, images, and plain text.
3. [HTML rendering](src/htmlnode.py) recursively converts the node tree into HTML.
4. [Page generation](src/generate_page.py) extracts the title, fills the template, and applies the configured base path. The result is [docs/blog/glorfindel/index.html](docs/blog/glorfindel/index.html).

## Tests

```sh
sh test.sh
```

The suite uses Python’s built-in `unittest` framework. Its 111 tests cover the parser and node classes, including [missing closing delimiters](src/test_inline_markdown.py), [unclosed code blocks and missing page titles](src/test_block_markdown.py), and [HTML serialization](src/test_htmlnode.py).

## Build for GitHub Pages

```sh
sh build.sh
```

This rebuilds the tracked `docs/` directory with the `/http-server/` prefix. Run it after local previews and before committing generated files. For a different project path, use `python3 src/main.py "/my-project/"`.

## Project background

Developed as part of the [Boot.dev static site generator course](https://www.boot.dev/courses/build-static-site-generator-python). The project focuses on implementing a practical subset of Markdown and tracing how a document becomes a web page. The Tolkien theme adds a custom SVG tree emblem, illustrated article cards, and responsive CSS.
