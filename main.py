from training_agent.agent import Agent


def main():
    agent = Agent()
    response = agent.run("Hello! What can you help me with?")
    print(response)


if __name__ == "__main__":
    main()
