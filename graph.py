from dotenv import load_dotenv
from langgraph.graph import END, START, StateGraph

from constants import FETCH_CODE_CHANGES_NODE, REVIEW_CODE_NODE
from nodes.fetch_code_changes_node import fetch_code_changes_node
from nodes.review_code_node import review_code_node
from state import GraphState

load_dotenv()

builder = StateGraph(GraphState)

builder.add_node(FETCH_CODE_CHANGES_NODE, fetch_code_changes_node)
builder.add_node(REVIEW_CODE_NODE, review_code_node)

builder.set_entry_point(FETCH_CODE_CHANGES_NODE)
builder.add_edge(FETCH_CODE_CHANGES_NODE, REVIEW_CODE_NODE)
builder.add_edge(REVIEW_CODE_NODE, END)

graph = builder.compile()
graph.get_graph().draw_mermaid_png(output_file_path='graph.png')