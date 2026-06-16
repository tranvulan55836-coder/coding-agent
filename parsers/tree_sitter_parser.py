from tree_sitter import Language
from tree_sitter import Parser

import tree_sitter_python


class TreeSitterParser:

    def __init__(self):

        self.language = Language(
            tree_sitter_python.language()
        )

        self.parser = Parser(
            self.language
        )

    def parse(
        self,
        code: str
    ):

        tree = self.parser.parse(
            bytes(code, "utf8")
        )

        return tree