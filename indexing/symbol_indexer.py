from indexing.models import (
    SymbolRecord
)

from parsers.python_parser import (
    PythonParser
)


class SymbolIndexer:

    def __init__(self):

        self.parser = PythonParser()

    def index_file(
        self,
        file_path: str,
        code: str
    ):

        symbols = []

        functions = (
            self.parser
            .get_functions(code)
        )

        for fn in functions:

            symbols.append(
                SymbolRecord(
                    name=fn.name,
                    symbol_type="function",
                    file_path=file_path,
                    start_line=fn.start_line,
                    end_line=fn.end_line
                )
            )

        classes = (
            self.parser
            .get_classes(code)
        )

        for cls in classes:

            symbols.append(
                SymbolRecord(
                    name=cls.name,
                    symbol_type="class",
                    file_path=file_path,
                    start_line=cls.start_line,
                    end_line=cls.end_line
                )
            )

        return symbols