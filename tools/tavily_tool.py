import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()


def tavily_search(query):
    key = os.getenv("TAVILY_API_KEY")
    if not key:
        return "Hotel search provider is not configured."
    try:
        response = TavilyClient(api_key=key).search(query=query, max_results=5)
    except Exception:
        return "Hotel search unavailable; do not invent verified availability or prices."

    results = []
    for i, r in enumerate(response.get("results", []), 1):
        title   = r.get("title", "Unknown")
        url     = r.get("url", "")
        
        # Grab the content
        snippet = r.get("content", "").strip()
        
        # 🐛 THE FIX: Remove Markdown header hashes so Streamlit doesn't render giant text
        snippet = snippet.replace("#", "")
        
        # Keep only the first 300 characters to avoid wall-of-text
        if len(snippet) > 300:
            snippet = snippet[:300].rsplit(" ", 1)[0] + "..."

        results.append(f"{i}. **{title}**\n   {url}\n   {snippet}")

    return "\n\n".join(results)