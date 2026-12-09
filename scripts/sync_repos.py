#!/usr/bin/env python3
"""Sync live star counts and descriptions from karpathy's GitHub repos into README.md.

Dependency-free: standard library only (urllib, json). Queries the GitHub REST
API, rebuilds the curriculum table between the REPO-TABLE markers in README.md,
and exits cleanly. Safe to run repeatedly (idempotent) and designed for the
weekly GitHub Action in .github/workflows/sync.yml.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request

API_URL = "https://api.github.com/users/karpathy/repos?per_page=100&sort=updated"
README_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "README.md")
START_MARKER = "<!-- REPO-TABLE:START -->"
END_MARKER = "<!-- REPO-TABLE:END -->"

# Curated tiers: (repo_name, complexity, core_concept, prerequisite)
TIERS = [
    ("Tier 1: Foundations", [
        ("micrograd", "~150 lines", "Reverse-mode autograd from scratch", "Python basics"),
        ("nn-zero-to-hero", "8 lectures", "Backprop to GPT, taught step by step", "micrograd"),
        ("makemore", "~250 lines", "Autoregressive char-level language models", "nn-zero-to-hero"),
        ("minbpe", "~400 lines", "Byte Pair Encoding tokenization", "makemore"),
    ]),
    ("Tier 2: GPT From Scratch", [
        ("minGPT", "~300 lines", "Minimal, readable GPT implementation", "minbpe"),
        ("nanoGPT", "~600 lines", "Fast, trainable GPT-2-style training loop (deprecated in favor of nanochat, but still the clearest read)", "minGPT"),
        ("nanochat", "Full-stack", "End-to-end ChatGPT clone, $100 budget", "nanoGPT"),
    ]),
    ("Tier 3: Bare-Metal C & CUDA", [
        ("llama2.c", "~1 file C", "LLM inference with zero dependencies", "nanoGPT"),
        ("llm.c", "~1 file CUDA", "LLM training in raw C/CUDA, no PyTorch", "llama2.c"),
    ]),
    ("Tier 4: Autonomous Agents, Utilities & Classic ML", [
        ("autoresearch", "Agentic", "Autonomous research agents on nanochat", "nanochat"),
        ("llm-council", "Small app", "Multiple LLMs deliberating on one answer", "nanochat"),
        ("rendergit", "~1 file", "Flatten a git repo into one static page", "none"),
        ("reader3", "Small app", "Reading books together with LLMs", "none"),
        ("arxiv-sanity-lite", "Small app", "TF-IDF/SVM paper recommender", "none"),
        ("convnetjs", "JS library", "CNNs trained entirely in the browser", "none"),
        ("char-rnn", "Torch/Lua", "Character-level RNNs (LSTM/GRU)", "makemore"),
    ]),
]


def fetch_repos():
    """Fetch all of karpathy's public repos from the GitHub API, paginated."""
    repos = {}
    page = 1
    while True:
        url = f"https://api.github.com/users/karpathy/repos?per_page=100&sort=updated&page={page}"
        request = urllib.request.Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "awesome-karpathy-sync-script",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                batch = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            sys.stderr.write(f"GitHub API request failed: HTTP {exc.code} {exc.reason}\n")
            sys.exit(1)
        except urllib.error.URLError as exc:
            sys.stderr.write(f"GitHub API request failed: {exc.reason}\n")
            sys.exit(1)

        if not isinstance(batch, list) or not batch:
            break
        for repo in batch:
            repos[repo["name"]] = repo
        if len(batch) < 100:
            break
        page += 1
    return repos


def format_stars(count):
    if count >= 1000:
        return f"{count / 1000:.1f}k".replace(".0k", "k")
    return str(count)


def build_table(repos):
    lines = []
    for tier_name, entries in TIERS:
        lines.append(f"\n**{tier_name}**\n")
        lines.append("| Repo | Stars | Complexity | Core Concept | Prerequisite |")
        lines.append("|------|------:|------------|--------------|---------------|")
        for name, complexity, concept, prereq in entries:
            repo = repos.get(name)
            if repo is None:
                stars = "?"
                link = name
            else:
                stars = format_stars(repo.get("stargazers_count", 0))
                link = f"[{name}]({repo['html_url']})"
            lines.append(f"| {link} | {stars} | {complexity} | {concept} | {prereq} |")
    return "\n".join(lines) + "\n"


def update_readme(table_markdown):
    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    pattern = re.compile(
        re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER), re.DOTALL
    )
    if not pattern.search(content):
        sys.stderr.write("README.md is missing REPO-TABLE markers; aborting.\n")
        sys.exit(1)

    if len(pattern.findall(content)) > 1:
        sys.stderr.write(
            "README.md contains more than one REPO-TABLE marker pair; aborting "
            "to avoid overwriting the wrong section.\n"
        )
        sys.exit(1)

    replacement = f"{START_MARKER}\n{table_markdown}{END_MARKER}"
    new_content = pattern.sub(replacement, content, count=1)

    if new_content == content:
        print("No changes: README.md repo table is already up to date.")
        return False

    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(new_content)
    print("Updated README.md repo table with live star counts.")
    return True


def main():
    repos = fetch_repos()
    missing = [name for tier in TIERS for name, *_ in tier[1] if name not in repos]
    if missing:
        sys.stderr.write(f"Warning: not found on github.com/karpathy: {', '.join(missing)}\n")
    table_markdown = build_table(repos)
    update_readme(table_markdown)


if __name__ == "__main__":
    main()
