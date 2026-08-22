from smolagents import Tool
from ddgs import DDGS


class WebSearchTool(Tool):
    name = "web_search"

    description = """
    Search the web for information. Use this for factual questions
    requiring external/current information.
    """

    inputs = {
        "query": {
            "type": "string",
            "description": "Search query"
        }
    }

    output_type = "string"

    def forward(self, query: str):
        results = []

        try:
            with DDGS() as ddgs:
                for r in ddgs.text(query, max_results=8):
                    results.append(
                        f"TITLE: {r.get('title')}\n"
                        f"BODY: {r.get('body')}\n"
                        f"URL: {r.get('href')}"
                    )
        except Exception as e:
            return f"Web search failed: {e}"

        return "\n\n".join(results)


web_search = WebSearchTool()
