from smolagents import Tool
import requests
from bs4 import BeautifulSoup


class ReadURLTool(Tool):
    name = "read_url"

    description = """
    Read and extract useful text from a webpage URL.
    """

    inputs = {
        "url": {
            "type": "string",
            "description": "URL to read"
        }
    }

    output_type = "string"

    def forward(self, url):
        response = requests.get(
            url,
            timeout=20,
            headers={
                "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 Chrome/151.0 Safari/537.36"
                )
            }
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for element in soup(["script", "style", "noscript"]):
            element.decompose()

        text = soup.get_text("\n", strip=True)
        return text[:15000]


read_url = ReadURLTool()
