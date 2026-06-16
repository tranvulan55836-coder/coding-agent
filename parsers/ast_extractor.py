from parsers.python_parser import (
    PythonParser
)

from parsers.ast_models import (
    ASTSummary
)


class ASTExtractor:

    def __init__(self):

        self.python_parser = (
            PythonParser()
        )

    def extract(
        self,
        code: str
    ):

        functions = (
            self.python_parser
            .get_functions(code)
        )

        classes = (
            self.python_parser
            .get_classes(code)
        )

        imports = (
            self.python_parser
            .get_imports(code)
        )

        return ASTSummary(
            functions=functions,
            classes=classes,
            imports=imports,
            calls=[]
        )