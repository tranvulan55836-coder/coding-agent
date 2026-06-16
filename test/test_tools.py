from tools.tool_registry import ToolRegistry


def test_registry():

    registry = ToolRegistry()

    assert registry.get_tool(
        "explain"
    ) is not None

    assert registry.get_tool(
        "test"
    ) is not None

    assert registry.get_tool(
        "bug"
    ) is not None