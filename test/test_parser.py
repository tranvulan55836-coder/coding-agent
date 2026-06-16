from parsers.python_parser import (
    PythonParser
)


def test_function_parse():

    code = """
def login():
    pass
"""

    parser = PythonParser()

    funcs = parser.get_functions(
        code
    )

    assert len(funcs) == 1

    assert funcs[0].name == "login"