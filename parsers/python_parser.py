from parsers.tree_sitter_parser import (
    TreeSitterParser
)

from parsers.ast_models import (
    FunctionInfo,
    ClassInfo,
    ImportInfo
)


class PythonParser:

    def __init__(self):

        self.parser = TreeSitterParser()

    def parse(
        self,
        code: str
    ):

        tree = self.parser.parse(code)

        return tree.root_node

    def get_functions(
        self,
        code: str
    ):

        root = self.parse(code)

        results = []

        for node in root.children:

            if node.type == "function_definition":

                name_node = (
                    node.child_by_field_name(
                        "name"
                    )
                )

                results.append(
                    FunctionInfo(
                        name=name_node.text.decode(),
                        start_line=node.start_point[0],
                        end_line=node.end_point[0]
                    )
                )

        return results

    def get_classes(
        self,
        code: str
    ):

        root = self.parse(code)

        results = []

        for node in root.children:

            if node.type == "class_definition":

                name_node = (
                    node.child_by_field_name(
                        "name"
                    )
                )

                results.append(
                    ClassInfo(
                        name=name_node.text.decode(),
                        start_line=node.start_point[0],
                        end_line=node.end_point[0]
                    )
                )

        return results

    def get_imports(
        self,
        code: str
    ):

        root = self.parse(code)

        imports = []

        for node in root.children:

            if node.type == "import_statement":

                imports.append(
                    ImportInfo(
                        module=node.text.decode()
                    )
                )

        return imports