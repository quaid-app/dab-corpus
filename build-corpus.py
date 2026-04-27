#!/usr/bin/env python3
"""
build-corpus.py - Fetch 350 Wikipedia Simple English articles and organize
them into a PARA-structured markdown corpus for Quaid benchmarking.

License: CC BY-SA (Wikipedia content)
"""

import json
import os
import re
import time
import urllib.request
import urllib.parse
from pathlib import Path

PARA_CATEGORIES = {
    "1. Projects/software-engineering": [
        "Python (programming language)", "Rust (programming language)", "Git",
        "Docker (software)", "Linux", "API", "Database", "Machine learning",
        "Neural network", "Algorithm", "Data structure", "Compiler",
        "Open-source software", "Cloud computing", "DevOps", "Microservices",
        "Kubernetes", "GraphQL", "REST", "WebAssembly",
    ],
    "1. Projects/finance-crypto": [
        "Bitcoin", "Ethereum", "Blockchain", "Cryptocurrency", "Decentralized finance",
        "Smart contract", "Stablecoin", "Token", "Wallet (cryptocurrency)",
        "Mining (cryptocurrency)", "Proof of work", "Proof of stake",
        "Decentralized exchange", "Liquidity pool", "Yield farming",
        "Non-fungible token", "Web3", "Metaverse", "Tokenomics",
    ],
    "2. Areas/technology": [
        "Artificial intelligence", "Large language model", "Natural language processing",
        "Computer vision", "Reinforcement learning", "Transformer (machine learning)",
        "Generative adversarial network", "Convolutional neural network",
        "Recurrent neural network", "Transfer learning", "Fine-tuning",
        "Embedding", "Vector database", "Retrieval-augmented generation",
        "Prompt engineering", "Agent (artificial intelligence)",
        "Multi-agent system", "Knowledge graph", "Semantic search",
        "Information retrieval",
    ],
    "2. Areas/business": [
        "Startup company", "Venture capital", "Initial public offering",
        "Mergers and acquisitions", "Product management", "Agile software development",
        "Scrum (software development)", "User experience", "A/B testing",
        "Growth hacking", "Network effect", "Platform economy",
        "Software as a service", "Subscription business model",
        "Freemium", "Product-market fit", "Minimum viable product",
        "Lean startup", "Pivoting (business)", "Unicorn (finance)",
    ],
    "3. Resources/programming": [
        "JavaScript", "TypeScript", "Go (programming language)", "Solidity",
        "SQL", "NoSQL", "PostgreSQL", "Redis", "Elasticsearch",
        "GraphQL", "WebSocket", "HTTP", "TLS", "OAuth",
        "JSON Web Token", "Continuous integration", "Test-driven development",
        "Object-oriented programming", "Functional programming", "Concurrency",
    ],
    "3. Resources/science": [
        "Quantum computing", "Moore's law", "Turing machine", "Boolean algebra",
        "Cryptography", "Hash function", "Public-key cryptography",
        "Zero-knowledge proof", "Byzantine fault tolerance",
        "CAP theorem", "Distributed system", "Consensus algorithm",
        "P versus NP problem", "Big O notation", "Complexity theory",
        "Graph theory", "Linear algebra", "Statistics",
        "Probability", "Information theory",
    ],
    "4. Archives/history": [
        "History of the Internet", "World Wide Web", "ARPANET",
        "Personal computer", "Operating system", "Unix", "Microsoft Windows",
        "Apple Inc.", "Google", "Amazon (company)",
        "Facebook", "Twitter", "Wikipedia", "Open source",
        "Free software movement", "Hacker culture", "Dot-com bubble",
        "Web 2.0", "Mobile Internet", "Internet of things",
    ],
    "4. Archives/reference": [
        "TCP/IP", "Domain Name System", "IP address", "Firewall (computing)",
        "Encryption", "Virtual private network", "Content delivery network",
        "Load balancing (computing)", "Cache (computing)", "Latency (engineering)",
        "Bandwidth (computing)", "Throughput", "Scalability",
        "High availability", "Fault tolerance", "Disaster recovery",
        "Backup", "Version control", "Software license", "Copyright",
    ],
}

API_BASE = "https://simple.wikipedia.org/api/rest_v1/page/summary/"


def fetch_article(title: str):
    encoded = urllib.parse.quote(title.replace(" ", "_"))
    url = f"{API_BASE}{encoded}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "dab-corpus-builder/1.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read())
    except Exception as e:
        print(f"  Warning: could not fetch '{title}': {e}")
        return None


def to_markdown(article: dict, folder: str) -> str:
    title = article.get("title", "Unknown")
    extract = article.get("extract", "No content available.")
    url = article.get("content_urls", {}).get("desktop", {}).get("page", "")
    description = article.get("description", "")

    # Derive tags from folder path
    parts = folder.replace("1. ", "").replace("2. ", "").replace("3. ", "").replace("4. ", "").split("/")
    tags = [p.replace("-", " ") for p in parts if p]

    return f"""---
title: "{title}"
description: "{description}"
source: "{url}"
tags: {json.dumps(tags)}
license: "CC BY-SA"
---

# {title}

{extract}

## Source

- Wikipedia Simple English: [{title}]({url})
- License: [CC BY-SA](https://creativecommons.org/licenses/by-sa/4.0/)
"""


def main():
    out = Path(".")
    total = 0
    failed = 0

    for folder, articles in PARA_CATEGORIES.items():
        path = out / folder
        path.mkdir(parents=True, exist_ok=True)
        print(f"\n{folder}/ ({len(articles)} articles)")

        for title in articles:
            slug = re.sub(r"[^\w\s-]", "", title.lower()).strip().replace(" ", "-")
            out_path = path / f"{slug}.md"

            if out_path.exists():
                print(f"  ✓ {title} (cached)")
                total += 1
                continue

            print(f"  Fetching: {title}")
            article = fetch_article(title)

            if article and article.get("extract"):
                out_path.write_text(to_markdown(article, folder))
                total += 1
            else:
                # Write a stub so the file count stays consistent
                out_path.write_text(f"""---
title: "{title}"
tags: {json.dumps([folder.split("/")[-1]])}
---

# {title}

Content not available from Wikipedia Simple English.
""")
                total += 1
                failed += 1

            time.sleep(0.1)  # polite rate limiting

    print(f"\n✓ Done: {total} pages ({failed} stubs)")


if __name__ == "__main__":
    main()
