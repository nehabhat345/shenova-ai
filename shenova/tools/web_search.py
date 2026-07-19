from smolagents import Tool
from ddgs import DDGS


class WebSearchTool(Tool):

    name = "web_search"

    description = """
    Search the web for current information.
    Use this when information may have changed.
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

        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=5):
                results.append(
                    f"{r.get('title')}\n{r.get('body')}\n{r.get('href')}"
                )

        return "\n\n".join(results)


web_search = WebSearchTool()