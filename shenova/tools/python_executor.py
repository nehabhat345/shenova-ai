from smolagents import Tool


class PythonExecutorTool(Tool):

    name = "run_python"

    description = """
    Execute Python code for calculations.
    """

    inputs = {
        "code": {
            "type": "string",
            "description": "Python code"
        }
    }

    output_type = "string"


    def forward(self, code):

        try:
            result = {}

            exec(
                code,
                {},
                result
            )

            return str(result)

        except Exception as e:
            return str(e)


run_python = PythonExecutorTool()