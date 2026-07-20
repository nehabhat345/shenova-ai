from shenova.agent import ShenovaAgent


def main():
    agent = ShenovaAgent()

    task = """
What is the capital of France?
Answer only with the city name.
"""

    response = agent.run(task)

    print(response)


if __name__ == "__main__":
    main()