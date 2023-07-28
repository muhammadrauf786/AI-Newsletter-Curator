# AI Newsletter Curator

A Content Creation pipeline that aggregates RSS feeds from major tech blogs, uses an AI "Editor-in-Chief" to filter out minor noise, and rewrites the top stories in an engaging, specific voice (like Morning Brew). It outputs a ready-to-send HTML email draft.

## Features
- **RSS Aggregation:** Uses `feedparser` to easily ingest structured standard XML from multiple sources.
- **AI Curation:** LLM filters out low-impact stories based on instructions.
- **Voice Mimicry:** Prompts the LLM to rewrite summaries in a casual, highly readable format.
- **HTML Templating:** Automatically generates an inline-styled HTML document ready to be pasted into Mailchimp or Substack.

## Setup & Installation
1. Ensure Python 3.9+ is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your environment variables in `.env`:
   ```text
   OPENAI_API_KEY=sk-...
   ```

## Usage
Run the pipeline via CLI:
```bash
python -m src.html_generator --limit 3
```

> **White-Hat Educational Disclaimer:** This tool is for educational purposes.
