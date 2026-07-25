import spaces
import gradio as gr

agent = None


@spaces.GPU
def ask_shenova(question):

    global agent

    if agent is None:
        from shenova.agent import ShenovaAgent
        agent = ShenovaAgent()

    return agent.solve(question)


demo = gr.Interface(
    fn=ask_shenova,
    inputs=gr.Textbox(
        label="Question",
        placeholder="Ask Shenova AI..."
    ),
    outputs=gr.Textbox(
        label="Answer"
    ),
    title="🚀 Shenova AI",
)


demo.launch()