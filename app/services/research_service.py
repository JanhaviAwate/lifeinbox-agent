
import os

from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()


def research_goal(
    goal: str,
    preferences: list[str] | None = None,
) -> list[dict]:

    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        raise ValueError("TAVILY_API_KEY is missing from .env")

    preferences = preferences or []

    query = f"""
    Find reliable and useful resources to help achieve this goal:
    {goal}

    Preferences:
    {", ".join(preferences)}

    Prioritize practical guides, official documentation,
    and trustworthy learning resources.
    """

    client = TavilyClient(api_key=api_key)

    response = client.search(
        query=query,
        search_depth="advanced",
        max_results=5,
    )

    results = []

    for item in response.get("results", []):
        results.append({
            "title": item.get("title", ""),
            "url": item.get("url", ""),
            "content": item.get("content", ""),
        })

    return results
