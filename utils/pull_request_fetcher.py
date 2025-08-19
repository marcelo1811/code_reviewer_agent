import requests
import os

GITHUB_TOKEN = os.getenv('GITHUB_TOKEN')
REPO_OWNER = os.getenv('REPO_OWNER')

class PullRequestFetcher:
    # === CONFIGURAÇÕES === #
    HEADERS = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "github-metrics-script"
    }

    @classmethod
    def fetch_pull_requests(self, repo_name, base_branch):
        """Busca todos os PRs mergeados na branch base dentro do período definido."""
        prs = []
        page = 1
        
        if (repo_name == self.REVI_INTEGRATOR_REPO):
            base_branch = 'develop'

        while True:
            url = f"https://api.github.com/repos/{REPO_OWNER}/{repo_name}/pulls"
            params = {
                "state": "open",
                "base": base_branch,
                "per_page": 100,
                "page": page
            }

            print(f"{repo_name}({base_branch}) - fetching page {page}")
            response = requests.get(url, headers=self.HEADERS, params=params)
            if response.status_code != 200:
                break

            data = response.json()
            print(f"success - page {page}")
            if not data:
                break
            for pr in data:
                pr["branch"] = base_branch
                pr["repo"] = repo_name

                prs.append(pr)

            page += 1
        return prs
    
    @classmethod
    def fetch_files(self, repo_name, pr_number):
        """Busca todos os arquivos de um PR."""
        url = f"https://api.github.com/repos/{REPO_OWNER}/{repo_name}/pulls/{pr_number}/files"
        response = requests.get(url, headers=self.HEADERS)
        print({
            'url': url,
            'headers': self.HEADERS,
        })
        return response.json()
