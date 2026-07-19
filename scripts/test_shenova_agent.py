from shenova.agent import ShenovaAgent


def main():

    agent = ShenovaAgent()

    response = agent.solve(
        """
What is the capital of France?
Answer only with the city name.
"""
    )

    print("\n=== Shenova Response ===")
    print(response)


if __name__ == "__main__":
    main()