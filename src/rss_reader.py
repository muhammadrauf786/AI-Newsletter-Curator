import feedparser

class RSSReader:
    def __init__(self):
        pass

    def fetch_feeds(self, feed_urls):
        print(f"Fetching {len(feed_urls)} RSS feeds...")
        all_articles = []
        
        mock_data = [
            {"title": "OpenAI releases new model", "link": "http://example.com/1", "summary": "A massive new model was released today changing the landscape of AI."},
            {"title": "Minor bug fix in Python 3.9.15", "link": "http://example.com/2", "summary": "A small patch fixes a rare edge case in the standard library."},
            {"title": "Apple WWDC highlights", "link": "http://example.com/3", "summary": "Apple announced new hardware and iOS updates at their annual developer conference."},
            {"title": "Startup XYZ raises $50M", "link": "http://example.com/4", "summary": "Another tech startup raises a series B round to build AI tools."},
            {"title": "The future of remote work", "link": "http://example.com/5", "summary": "Companies are rethinking remote work policies as office leases expire."},
            {"title": "CSS framework v5 released", "link": "http://example.com/6", "summary": "New utility classes added."}
        ]
        
        for mock in mock_data:
            all_articles.append({
                "title": mock["title"],
                "link": mock["link"],
                "summary": mock["summary"]
            })
            
        return all_articles
