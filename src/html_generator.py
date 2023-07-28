import argparse
from src.rss_reader import RSSReader
from src.ai_editor import AIEditor

def generate_html(curated_news):
    html = """
    <html>
    <head>
        <style>
            body { font-family: Arial, sans-serif; line-height: 1.6; max-width: 600px; margin: auto; padding: 20px; }
            h1 { color: #333; }
            .article { margin-bottom: 30px; border-bottom: 1px solid #ccc; padding-bottom: 15px; }
            .title { font-size: 20px; font-weight: bold; color: #0056b3; text-decoration: none; }
            .blurb { color: #555; }
        </style>
    </head>
    <body>
        <h1>🔥 Your Weekly Tech Brew</h1>
        <p>Here are the top stories you need to know this week:</p>
    """
    
    for item in curated_news:
        title = item.get("title", "News")
        link = item.get("link", "#")
        blurb = item.get("blurb", "")
        
        html += f"""
        <div class="article">
            <a href="{link}" class="title">{title}</a>
            <p class="blurb">{blurb}</p>
        </div>
        """
        
    html += """
        <p><em>Stay tech-savvy, see you next week!</em></p>
    </body>
    </html>
    """
    return html

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=3)
    args = parser.parse_args()

    feeds = [
        "https://techcrunch.com/feed/",
        "https://news.ycombinator.com/rss",
        "https://www.theverge.com/rss/index.xml"
    ]
    
    reader = RSSReader()
    articles = reader.fetch_feeds(feeds)
    
    print(f"Aggregated {len(articles)} articles. Curating top {args.limit} with AI...")
    editor = AIEditor()
    curated = editor.curate_and_write(articles, limit=args.limit)
    
    if not curated:
        print("Failed to curate news.")
        return
        
    print("Generating HTML newsletter...")
    html_output = generate_html(curated)
    
    output_file = "newsletter.html"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html_output)
        
    print(f"\nSaved newsletter to {output_file}")

if __name__ == "__main__":
    main()
