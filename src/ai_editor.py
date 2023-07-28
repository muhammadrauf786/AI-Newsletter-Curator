import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class AIEditor:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def curate_and_write(self, articles, limit=3):
        if not self.client.api_key:
            return [
                {"title": "Mock News", "blurb": "This is a mock newsletter blurb."}
            ]
            
        context = ""
        for i, a in enumerate(articles):
            context += f"Article {i}:\nTitle: {a['title']}\nSummary: {a['summary']}\nLink: {a['link']}\n\n"
            
        prompt = f"""
        You are the Editor-in-Chief of a popular tech newsletter (like Morning Brew).
        Review the following articles from RSS feeds.
        Select the top {limit} most interesting/impactful stories. Ignore minor patches or boring updates.
        For each selected story, write a catchy, casual 2-3 sentence summary in a fun, engaging voice.
        
        Articles:
        {context}
        
        Return exactly a JSON object with a key 'news' containing a list of objects:
        {{
            "news": [
                {{
                    "title": "Original Title",
                    "link": "Original Link",
                    "blurb": "Your fun 2-3 sentence summary."
                }}
            ]
        }}
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.5,
                response_format={"type": "json_object"}
            )
            data = json.loads(response.choices[0].message.content)
            return data.get("news", [])
        except Exception as e:
            print(f"LLM Error: {e}")
            return []
