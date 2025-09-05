import requests

def get_news():
    # Uses NewsAPI (free tier) or public RSS; here, a simple example with public feed
    try:
        resp = requests.get("https://newsapi.org/v2/top-headlines?country=us&apiKey=demo", timeout=5)
        if resp.ok:
            articles = resp.json().get("articles", [])
            if articles:
                return f"Top story: {articles[0]['title']}"
            else:
                return "No news found."
        else:
            return "News service not available."
    except Exception:
        return "Error fetching news."