import os
import re
from dotenv import load_dotenv
from crewai.tools import tool
from firecrawl import FirecrawlApp

load_dotenv()

@tool
def web_search_tool(query: str):

    app = FirecrawlApp(api_key=os.getenv("FIRECRAWL_API_KEY"))

    response = app.search(
        query=query,
        limit=2,
        scrape_options={
            "formats": ["markdown"]
        },
    )

    cleaned_chunks = []

    for doc in (response.web or []):
        metadata = getattr(doc, 'metadata', None)
        markdown = getattr(doc, 'markdown', '')

        cleaned = re.sub(r"\\+|\n+", "", markdown).strip()
        cleaned = re.sub(r"\[[^\]]+\]\([^\)]+\)|https?://[^\s]+", "", cleaned)

        cleaned_chunks.append({
            'title': getattr(metadata, 'title', '') if metadata else '',
            'url': getattr(metadata, 'url', '') if metadata else '',
            'markdown': cleaned,
        })
    
    return cleaned_chunks if cleaned_chunks else "검색 결과가 없습니다."
