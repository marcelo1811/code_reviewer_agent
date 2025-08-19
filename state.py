from typing import Any, TypedDict

from chains.code_reviewer_chain import HunkComment

class CodeChange(TypedDict):
    """
    Represents a file patch.
    """
    file_name: str
    code: str

class GraphState(TypedDict):
    """
    Represents the state of our graph.
    
    Attributes:
        pr_number: int
        repo_name: str
        code_changes: list[CodeChange]
    """
    pr_number: int
    repo_name: str
    code_changes: list[CodeChange]
    review_comments: Any