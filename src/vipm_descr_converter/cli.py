

import click

from marko import Markdown
from .vipm_renderer import VipmDescRenderer




def main() -> None:
    print("Hello from vipm-descr-converter!")


    # Markdown renderer (normalizes markdown)
    md_to_vipm = Markdown(renderer=VipmDescRenderer)
    normalized = md_to_vipm("# Heading\n\n\nExtra newlines")

    print(normalized)
