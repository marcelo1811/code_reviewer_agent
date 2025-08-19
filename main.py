from dotenv import load_dotenv
import json

load_dotenv()

from graph import graph

if __name__ == "__main__":
    print('---STARTING REVIEW---')
    result = graph.invoke({
        "repo_name": "revi-integrator",
        "pr_number": 228
    })

    # save to txt file
    review_comments = result['review_comments']

    # human readable print
    print('-' * 100)
    print(review_comments)
    print('-' * 100)

    # print human readable
    print('-' * 100)
    file_comments = {}
    for file_result in review_comments:
        file_name = file_result['file_name']
        print(f"File: {file_result['file_name']}")
        print()
        hunk_comments = {}
        for comment in file_result['comments']:
            if comment['hunk'] not in hunk_comments:
                hunk_comments[comment['hunk']] = []
            hunk_comments[comment['hunk']].append(comment['comment'])
        
        if file_name not in file_comments:
            file_comments[file_name] = []
        file_comments[file_name].append(hunk_comments)

    print(file_comments)
    with open("review_report.md", "w", encoding="utf-8") as f:
        for file_name, hunk_comments_list in file_comments.items():
            f.write(f"# {file_name}\n\n")
            for hunk_comments in hunk_comments_list:
                for hunk, comments in hunk_comments.items():
                    f.write("```diff\n")
                    f.write(hunk + "\n")
                    f.write("```\n\n")
                    f.write("### 💬 Comments\n\n")
                    for index, comment in enumerate(comments, start=1):
                        f.write(f"- **{index}.** {comment}\n")
                    f.write("\n---\n\n")

    print('---ENDING REVIEW---')
