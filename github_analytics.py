# GitHub analyzer module

import requests
import pandas as pd
import matplotlib.pyplot as plt
import time


def get_github_commits(owner, repo):
    # Get commits from GitHub
    url = f"https://api.github.com/repos/{owner}/{repo}/commits"

    # Get 100 commits (max per page)
    response = requests.get(url, params={"per_page": 100})

    if response.status_code == 403:
        print("Rate limit hit, waiting...")
        time.sleep(60)
        response = requests.get(url, params={"per_page": 100})

    commits = response.json()

    # Extract the fields we need
    data = []
    for commit in commits:
        data.append(
            {
                "sha": commit["sha"],
                "message": commit["commit"]["message"],
                "author": commit["commit"]["author"]["name"],
                "author_email": commit["commit"]["author"]["email"],
                "date": commit["commit"]["author"]["date"],
                "committer": commit["commit"]["committer"]["name"],
                "committer_email": commit["commit"]["committer"]["email"],
                "committer_date": commit["commit"]["committer"]["date"],
                "author_login": (
                    commit.get("author", {}).get("login", "")
                    if commit.get("author")
                    else ""
                ),
                "committer_login": (
                    commit.get("committer", {}).get("login", "")
                    if commit.get("committer")
                    else ""
                ),
            }
        )

    return pd.DataFrame(data)


def plot_commits_histogram(commits_df):
    # Plot bar chart with user names on x-axis
    author_counts = commits_df["author"].value_counts()

    plt.figure(figsize=(12, 8))
    bars = plt.bar(
        range(len(author_counts)),
        author_counts.values,
        color="skyblue",
        alpha=0.7,
        edgecolor="black",
        linewidth=0.5,
    )

    # Set x-axis labels to author names
    plt.xticks(range(len(author_counts)), author_counts.index, rotation=45, ha="right")
    plt.xlabel("Authors")
    plt.ylabel("Number of Commits")
    plt.title("Commits per Author in Repository")
    plt.grid(True, alpha=0.3, axis="y")

    # Add value labels on top of bars
    for i, bar in enumerate(bars):
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2.0,
            height + 0.1,
            f"{int(height)}",
            ha="center",
            va="bottom",
            fontsize=8,
        )

    plt.tight_layout()
    plt.show()

    return author_counts


def get_most_active_user(commits_df, verbose=True):
    # Find most active user
    # Find who has most commits
    author_counts = commits_df["author"].value_counts()
    most_active = author_counts.index[0]
    commit_count = author_counts.iloc[0]

    if verbose:
        print(f"Most active: {most_active} with {commit_count} commits")

    # Get their GitHub username
    user_data = commits_df[commits_df["author"] == most_active].iloc[0]
    github_username = user_data.get("author_login", "")

    if github_username:
        # Get info from GitHub
        user_url = f"https://api.github.com/users/{github_username}"
        response = requests.get(user_url)

        if response.status_code == 200:
            user_info = response.json()

            if verbose:
                print(f"GitHub: {user_info.get('login', 'N/A')}")
                print(f"Name: {user_info.get('name', 'N/A')}")
                print(f"Repos: {user_info.get('public_repos', 'N/A')}")
                print(f"Followers: {user_info.get('followers', 'N/A')}")

            return user_info
        else:
            if verbose:
                print("Could not get info")
            return None
    else:
        if verbose:
            print("No GitHub username")
        return None


def analyze_repository(owner, repo, plot=True, verbose=True):
    # Analyze a GitHub repo
    print(f"Analyzing {owner}/{repo}...")

    # Get commits
    commits_df = get_github_commits(owner, repo)
    print(f"Found {len(commits_df)} commits")

    # Plot histogram if requested
    if plot:
        plot_commits_histogram(commits_df)

    # Find most active user
    most_active_info = get_most_active_user(commits_df, verbose=verbose)

    return {
        "commits_df": commits_df,
        "most_active_user": most_active_info,
        "total_commits": len(commits_df),
        "total_authors": commits_df["author"].nunique(),
    }


# Test the module
if __name__ == "__main__":
    result = analyze_repository("numpy", "numpy")
    print(f"Done: {result['total_commits']} commits, {result['total_authors']} authors")
