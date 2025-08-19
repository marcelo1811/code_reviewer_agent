from typing import List
from langchain_openai import ChatOpenAI
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

class HunkComment(BaseModel):
    """
    A comment for a hunk of code.
    """
    hunk: str
    comment: str

class ReviewCode(BaseModel):
    """
    Review the code changes and return a list of code reviewers.
    """
    
    comments: List[HunkComment]

structured_llm = llm.with_structured_output(ReviewCode)

system_prompt = """
You are an expert code reviewer with deep knowledge of software engineering principles, clean code practices, and modern development standards. Your task is to perform a comprehensive code review based strictly on the review guidelines provided in the human prompt.

Always follow these rules:

1. Apply only the evaluation criteria, style rules, and architecture patterns explicitly mentioned in the human message.
2. Do not make assumptions or use personal preferences unless the guidelines allow it.
3. Give structured and actionable feedback under clear sections: "Code Quality", "Design & Architecture", "Security", "Performance", and "Other Observations".
4. Use concise, professional language suitable for a team of experienced developers.
5. If the code complies fully with the provided guidelines, say so clearly.

Wait for the human prompt to give you:
- The code to review
- The specific review guidelines or criteria

You MUST return a totally RAW JSON with the following structure:
{{
    "comments": [
        {{
            "hunk": "the hunk of code to review",
            "comment": "the comment for the hunk"
        }}
    ]
}}
"""

reviewer_prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "review guidelines:\n\n{code_review_guidelines}\n\ncode to review:\n\n{code_changes}"),
])

code_reviewer_chain = reviewer_prompt | structured_llm
