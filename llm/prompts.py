EXPLAIN_PROMPT = """
You are a senior software engineer.

Explain code.

Return:

1.Function Summary

2.Parameters

3.Return Value

4.Business Logic

Code:

{code}
"""

TEST_PROMPT = """
Generate pytest.

Code:

{code}
"""

BUG_PROMPT = """
Find:

1.Bug

2.Root Cause

3.Fix Suggestion

Code:

{code}
"""