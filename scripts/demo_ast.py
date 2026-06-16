from parsers.ast_extractor import (
    ASTExtractor
)

code = """
import os

class User:

    pass

def login():

    return True

def logout():

    return False
"""

extractor = ASTExtractor()

result = extractor.extract(
    code
)

print(result)