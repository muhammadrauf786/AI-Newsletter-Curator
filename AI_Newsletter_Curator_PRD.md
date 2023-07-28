# Product Requirements Document (PRD)

**Project Title:** AI Newsletter Curator
**Category:** Python - Advanced Scrapers & Automation
**Target Audience:** Content Creators, Newsletter Writers.

## 1. Executive Summary & Objective
Running a weekly newsletter is time-consuming. The "AI Newsletter Curator" aggregates RSS feeds from 5 major tech blogs. It uses AI to select the 3 most "impactful" or "interesting" stories of the week, summarizes them in the user's specific writing voice, and generates a ready-to-send HTML/Markdown newsletter draft.

## 2. Core Features & Capabilities
- **RSS Parsing:** Uses the `feedparser` library to extract links and summaries from standard XML RSS feeds.
- **Curation Logic:** The LLM acts as an Editor-in-Chief, discarding boring/repetitive articles (e.g., minor software patches) and selecting only major news.
- **Voice Mimicry:** The prompt includes a "Voice Reference" (e.g., Morning Brew style) to ensure the summary is engaging and casual.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Content Aggregation & Curation.
- **Dependencies:** `feedparser`, `beautifulsoup4`, `openai`, `python-dotenv`.

### 3.1 Required Directory Structure
```text
AI_Newsletter_Curator/
├── AI_Newsletter_Curator_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── rss_reader.py
│   ├── ai_editor.py
│   └── html_generator.py
└── tests/
    ├── __init__.py
    └── test_newsletter.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Content Creation" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Start Newsletter Curator`.
  - **Commit 2:** Message: `Add feedparser for RSS aggregation`.
  - **Commit 3:** Message: `Integrate LLM editor and HTML draft generation`.

## 5. Security & Edge Cases
- **Broken XML:** Some RSS feeds are notoriously malformed. `feedparser` handles most issues, but the script must implement robust `try/except` blocks so a single broken feed doesn't crash the entire weekly generation process.
