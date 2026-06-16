from tools.explain_tool import ExplainTool


code = """
def add(a,b):
    return a+b
"""

tool = ExplainTool()

result = tool.run(code)

print(result)