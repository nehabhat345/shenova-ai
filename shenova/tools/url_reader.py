from smolagents import Tool
import requests
from bs4 import BeautifulSoup


class ReadURLTool(Tool):

    name = "read_url"

    description = """
    Read and extract text from a webpage URL.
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
            timeout=10,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        return soup.get_text(
            "\n",
            strip=True
        )[:5000]


read_url = ReadURLTool()