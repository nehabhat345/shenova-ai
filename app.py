import gradio as gr

agent = None


def ask_shenova(question):

    global agent

    if agent is None:
        from shenova.agent import ShenovaAgent
        agent = ShenovaAgent()

    return agent.solve(question)


demo = gr.Interface(
    fn=ask_shenova,
    inputs=gr.Textbox(
        lines=5,
        label="Question",
        placeholder="Ask Shenova AI..."
    ),
    outputs=gr.Textbox(
        lines=10,
        label="Answer"
    ),
    title="🚀 Shenova AI",
    description="GAIA benchmark AI agent"
)


demo.launch()