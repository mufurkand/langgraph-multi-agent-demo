from langchain_core.tools import tool
from ddgs import DDGS


@tool
def web_search(query: str) -> str:
    """
    Searches the web using the query string. Returns the top 5 results on DuckDuckGo.
    """
    result: list[dict[str, str]] = DDGS().text(query, max_results=5)
    return "\n\n".join(
        f"Title: {r['title']}\nURL: {r['href']}\nSnippet: {r['body']}" for r in result
    )


__all__ = ["web_search"]
