from smolagents import Tool

from transformers import pipeline



class ImageReaderTool(Tool):


    name = "read_image"


    description = """
    Analyze images for GAIA benchmark.
    Handles screenshots, diagrams, chess positions,
    and visual questions.
    """


    inputs = {

        "path": {

            "type": "string",

            "description": "Image file path"

        }

    }


    output_type = "string"



    def __init__(self):

        super().__init__()


        self.vision = pipeline(

            "image-text-to-text",

            model="Salesforce/blip-image-captioning-base"

        )



    def forward(
        self,
        path
    ):


        try:


            result = self.vision(

                path,

                max_new_tokens=80

            )


            caption = result[0]["generated_text"]



            return f"""

IMAGE ANALYSIS:

{caption}


Instructions:
- Use visible image information.
- Do not guess missing details.
- If chess board is visible, describe pieces and possible moves.
- If text is visible, extract it.

"""


        except Exception as e:

            return f"Image analysis failed: {e}"



read_image = ImageReaderTool()