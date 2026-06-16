from tools.explain_tool import ExplainTool
from tools.test_tool import TestTool
from tools.bugfix_tool import BugFixTool
from tools.code_search_tool import CodeSearchTool
from tools.ast_tool import ASTTool
from tools.repo_index_tool import (
    RepoIndexTool
)
from tools.index_repo_tool import (
    IndexRepoTool
)
from tools.repo_qa_tool import (
    RepoQATool
)
from tools.memory_tool import (
    MemoryTool
)
class ToolRegistry:

    def __init__(self):

        self.tools = {
            "explain": ExplainTool(),
            "test": TestTool(),
            "bug": BugFixTool(),
            "search": CodeSearchTool(),
            "ast": ASTTool(),
            "repo_index": RepoIndexTool(),
            "index_repo": IndexRepoTool(),
            "repo_qa": RepoQATool(),
            "memory": MemoryTool()
        }

    def get_tool(
        self,
        name: str
    ):

        return self.tools.get(name)

    def list_tools(self):

        return list(
            self.tools.keys()
        )