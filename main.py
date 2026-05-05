from training_agent.agent import Agent
from training_agent.tools import WEB_SEARCH_TOOL


def main():
    agent = Agent()
    agent.register_tool(WEB_SEARCH_TOOL)
    response = agent.run("What are the latest developments in AI this week?")
    print(response)


if __name__ == "__main__":
    main()
