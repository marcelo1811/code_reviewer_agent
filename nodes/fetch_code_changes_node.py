from state import GraphState
from utils.pull_request_fetcher import PullRequestFetcher
import re


def fetch_code_changes_node(state: GraphState):
    print("---FETCH_PULL_REQUESTS_NODE---")
    repo_name = state["repo_name"]
    pr_number = state["pr_number"]
    pr = PullRequestFetcher.fetch_files(repo_name, pr_number)

    file_patches = []
    for file in pr:
        file_name = file["filename"]
        patch = file["patch"]

        # remove all lines that start with '-'
        patch = "\n".join(
            [line for line in patch.split("\n") if not line.startswith("-")]
        )

        hunks = [h.strip() for h in re.split(r"(?=@@)", patch) if h.strip()]
        # remmove hunks that have only one line
        hunks = [h for h in hunks if len(h.split("\n")) > 1]
        for hunk in hunks[2:3]:
            file_patches.append({"file_name": file_name, "code": hunk})

    return {
        "code_changes": file_patches
    }
