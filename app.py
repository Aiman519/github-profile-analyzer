import requests
from collections import Counter
from rich.console import Console
from rich.table import Table

console = Console()

BASE_URL = "https://api.github.com/users"


# def fetch_user(username):
#     url = f"{BASE_URL}/{username}"

#     try:
#         response = requests.get(url, timeout=5)

#         if response.status_code == 404:
#             console.print("[red]User not found.[/red]")
#             return None

#         response.raise_for_status()
#         return response.json()

#     except requests.exceptions.Timeout:
#         console.print("[red]Request timed out.[/red]")

#     except requests.exceptions.RequestException:
#         console.print("[red]GitHub API error occurred.[/red]")

#     return None


# def fetch_repositories(username):
#     url = f"{BASE_URL}/{username}/repos"

#     try:
#         response = requests.get(url, timeout=5)
#         response.raise_for_status()
#         return response.json()

#     except requests.exceptions.RequestException:
#         return []


# def analyze_repositories(repos):
#     total_stars = 0
#     languages = []

#     for repo in repos:
#         total_stars += repo.get("stargazers_count", 0)

#         language = repo.get("language")
#         if language:
#             languages.append(language)

#     most_used_language = "N/A"

#     if languages:
#         language_count = Counter(languages)
#         most_used_language = language_count.most_common(1)[0][0]

#     return total_stars, most_used_language


# def display_profile(user_data, repos):
#     table = Table(title="GitHub Profile Analysis")

#     table.add_column("Field", style="cyan")
#     table.add_column("Value", style="green")

#     total_stars, most_used_language = analyze_repositories(repos)

#     table.add_row("Name", str(user_data.get("name")))
#     table.add_row("Username", user_data.get("login"))
#     table.add_row("Followers", str(user_data.get("followers")))
#     table.add_row("Following", str(user_data.get("following")))
#     table.add_row("Public Repos", str(user_data.get("public_repos")))
#     table.add_row("Most Used Language", most_used_language)
#     table.add_row("Total Stars", str(total_stars))
#     table.add_row("Profile URL", user_data.get("html_url"))

#     console.print(table)

#     if repos:
#         repo_table = Table(title="Top Repositories")

#         repo_table.add_column("Repository")
#         repo_table.add_column("Stars")

#         sorted_repos = sorted(
#             repos,
#             key=lambda repo: repo.get("stargazers_count", 0),
#             reverse=True
#         )

#         for repo in sorted_repos[:5]:
#             repo_table.add_row(
#                 repo.get("name"),
#                 str(repo.get("stargazers_count"))
#             )

#         console.print(repo_table)


# def main():
#     console.print("[bold blue]GitHub Profile Analyzer[/bold blue]")

#     username = input("Enter GitHub username: ").strip()

#     if not username:
#         console.print("[red]Username cannot be empty.[/red]")
#         return

#     user_data = fetch_user(username)

#     if not user_data:
#         return

#     repos = fetch_repositories(username)

#     display_profile(user_data, repos)


# if __name__ == "__main__":
#     main()