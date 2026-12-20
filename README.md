# 🔍 GitHub Profile Analyzer

Generate a clean Markdown report for **any GitHub profile** — stats, language breakdown with bars, and top repositories. Built with **Python** and the public GitHub REST API. No token or third-party packages required.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![GitHub API](https://img.shields.io/badge/GitHub_API-181717?style=for-the-badge&logo=github&logoColor=white)

## ✨ Features

- 📊 Profile stats — repos, followers, total stars & forks, original vs forked
- 💻 Language breakdown with percentage bars
- ⭐ Top 5 repositories ranked by stars (forks excluded, so it's *your* work)
- 📄 Output to terminal or save as a Markdown file
- 🛡️ Friendly error handling for unknown users and API rate limits
- ✅ Fully unit-tested analysis logic (tests need no network)

## 🚀 Usage

Requires Python 3.9+:

```bash
# Print a report
python analyzer.py adarshkummarfr

# Save it to a file
python analyzer.py torvalds --output torvalds.md
```

### Example output

```markdown
# GitHub Profile Report: Adarsh Kumar (@adarshkummarfr)

## 📊 Stats
- **Public repositories:** 6 (6 original, 0 forks)
- **Total stars earned:** 0

## 💻 Languages
- **Python** — 2 repo(s), 66.7% █████████████
- **JavaScript** — 1 repo(s), 33.3% ███████
```

> Note: unauthenticated GitHub API requests are limited to 60/hour per IP — plenty for personal use.

## 🧪 Running Tests

```bash
python -m unittest -v
```

## 🛠️ How It Works

`fetch_profile()` calls `GET /users/{username}` and `GET /users/{username}/repos` via `urllib`. The analysis functions (`language_breakdown`, `top_repositories`, `profile_stats`) are pure functions over the returned JSON, and `render_markdown()` formats the final report — a clean separation that makes everything easy to test.

## 🔮 Roadmap

- [ ] Contribution activity summary
- [ ] Compare two profiles side by side
- [ ] Optional token support for higher rate limits

## 👤 Author

**Adarsh Kumar** — [GitHub](https://github.com/adarshkummarfr) · [LinkedIn](https://www.linkedin.com/in/adarsh-kumar-1b7a11342/)
