import os

# Force CPU execution before importing torch/transformers
os.environ["CUDA_VISIBLE_DEVICES"] = ""

import gradio as gr

from shenova.agent import ShenovaAgent


agent = ShenovaAgent()


def solve_question(question):
    return agent.solve(question)


demo = gr.Interface(
    fn=solve_question,
    inputs=gr.Textbox(
        label="GAIA Question",
        placeholder="Enter a question..."
    ),
    outputs=gr.Textbox(
        label="Shenova Answer"
    ),
    title="Shenova AI",
    description="AI agent for the GAIA benchmark."
)


if __name__ == "__main__":
    demo.launch()