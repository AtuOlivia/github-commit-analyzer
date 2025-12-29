# GitHub Commit Analyzer

A Python project for analyzing GitHub repository commit patterns and comparing data storage formats (CSV vs Pickle).

## Overview

This project explores:
- GitHub API integration to fetch commit data
- Analysis of commit patterns and contributor statistics
- Comparison of different data storage formats (CSV vs Pickle) in terms of file size and performance

## Features

- Fetch commits from GitHub repositories using the GitHub API
- Extract commit metadata (author, date, message, etc.)
- Visualize commit patterns and contributor activity
- Compare CSV and Pickle file formats for storing NumPy arrays

## Requirements

Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

```python
from github_analytics import get_github_commits, plot_commits_histogram

# Get commits from a repository
commits_df = get_github_commits(owner="numpy", repo="numpy")

# Plot commit histogram
plot_commits_histogram(commits_df)
```

## Files

- `github_analytics.py` - Main module for GitHub API integration and analysis
- `ps1.qmd` - Quarto document with detailed analysis and results
- `requirements.txt` - Python package dependencies

## Data Storage Format Comparison

The project includes analysis comparing CSV and Pickle formats for storing NumPy arrays, examining file size differences and use cases for each format.

## Author

AtuOlivia

## License

This project was created for STAT243 Statistical Computing course.

