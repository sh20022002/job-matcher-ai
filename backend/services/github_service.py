import requests
from typing import List

class GitHubService:
    def __init__(self, token: str, username: str):
        self.token = token
        self.username = username
        self.base_url = "https://api.github.com"
        self.headers = {"Authorization": f"token {token}"}
    
    def fetch_user_repos(self) -> List[dict]:
        """Fetch all public repos for the user"""
        try:
            response = requests.get(
                f"{self.base_url}/users/{self.username}/repos",
                headers=self.headers,
                params={"sort": "updated", "per_page": 100}
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error fetching repos: {e}")
            return []
    
    def get_repo_details(self, repo_name: str) -> dict:
        """Get detailed information about a specific repo"""
        try:
            response = requests.get(
                f"{self.base_url}/repos/{self.username}/{repo_name}",
                headers=self.headers
            )
            response.raise_for_status()
            repo = response.json()
            
            return {
                "repo_name": repo.get("name", ""),
                "url": repo.get("html_url", ""),
                "description": repo.get("description", ""),
                "language": repo.get("language", ""),
                "stars": repo.get("stargazers_count", 0),
                "forks": repo.get("forks_count", 0),
                "topics": repo.get("topics", [])
            }
        except Exception as e:
            print(f"Error fetching repo details: {e}")
            return {}
    
    def get_top_repos(self, count: int = 3) -> List[dict]:
        """Get top N repositories by stars"""
        repos = self.fetch_user_repos()
        sorted_repos = sorted(repos, key=lambda r: r.get("stargazers_count", 0), reverse=True)
        return [self.get_repo_details(repo["name"]) for repo in sorted_repos[:count]]
    
    def extract_learnings_and_problems(self, repo: dict) -> dict:
        """Extract learnings and problems solved from repo (can be enhanced with README parsing)"""
        # This is a simplified version - in production, you'd parse README files
        return {
            "repo_name": repo["repo_name"],
            "url": repo["url"],
            "description": repo["description"],
            "learnings": [
                f"Built with {repo.get('language', 'Multiple languages')}",
                f"Maintained {repo.get('stars', 0)} stars worth of community interest",
                "Collaborated with potential contributors"
            ],
            "problems_solved": [
                repo.get("description", "Check repository for details"),
                f"Solved challenges in {repo.get('language', 'software development')}"
            ]
        }
