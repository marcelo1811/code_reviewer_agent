from chains.code_reviewer_chain import code_reviewer_chain
from state import GraphState

def review_code_node(state: GraphState):
    print('---REVIEW_CODE_NODE---')
    code_changes = state['code_changes']
    review_comments = []
    for code_change in code_changes:
        # service or handler
        file_name = code_change['file_name'].lower()
        if 'service' in file_name or 'handler' in file_name:
            result = code_reviewer_chain.invoke({
                'code_changes': code_change['code'],
                'code_review_guidelines': """
                - every function must start with a comment explaining what it does
                - every function must follow camelCase
                - every function name must starts with potato_
                - should not contain "any" type
                - every function must be private
                """
            })
            review_comments.append({
                'comments': [c.model_dump() for c in result.comments],
                'file_name': code_change['file_name']
            })
    return {
        'review_comments': review_comments
    }