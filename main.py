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
    
    print('---GENERATING REVIEW REPORT---')
    reviews = result['reviews']
    
    # comments_by_file eg:
    # { [file_name]: [{ [hunk]: comment[] }] }
    comments_by_file = {}

    for review in reviews:
        file_name = review['file_name']
        
        # comments_by_hunk eg:
        # { [hunk]: comment[] }
        comments_by_hunk = {}

        for comment in review['comments']:
            if comment['hunk'] not in comments_by_hunk:
                comments_by_hunk[comment['hunk']] = []
            comments_by_hunk[comment['hunk']].append(comment['comment'])
        
        if file_name not in comments_by_file:
            comments_by_file[file_name] = []
        comments_by_file[file_name].append(comments_by_hunk)


    with open("review_report.md", "w", encoding="utf-8") as f:
        for file_name, hunk_comments_list in comments_by_file.items():
            f.write(f"# {file_name}\n\n")
            for comments_by_hunk in hunk_comments_list:
                for hunk, comments in comments_by_hunk.items():
                    f.write("```diff\n")
                    f.write(hunk + "\n")
                    f.write("```\n\n")
                    f.write("### 💬 Comments\n\n")
                    for index, comment in enumerate(comments, start=1):
                        f.write(f"- **{index}.** {comment}\n")
                    f.write("\n---\n\n")

    print('You can find the review report in the `review_report.md` file')
