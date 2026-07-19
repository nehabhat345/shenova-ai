from smolagents import Tool
from PyPDF2 import PdfReader


class ReadPDFTool(Tool):

    name = "read_pdf"

    description = """
    Extract text from PDF files.
    """

    inputs = {
        "path": {
            "type": "string",
            "description": "PDF file path"
        }
    }

    output_type = "string"


    def forward(self, path):

        reader = PdfReader(path)

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text[:10000]


class ReadTextFileTool(Tool):

    name = "read_text_file"

    description = """
    Read a text file.
    """

    inputs = {
        "path": {
            "type": "string",
            "description": "Text file path"
        }
    }

    output_type = "string"


    def forward(self, path):

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:
            return f.read()


read_pdf = ReadPDFTool()
read_text_file = ReadTextFileTool()