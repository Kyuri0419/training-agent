from training_agent.tools.web_search import WEB_SEARCH_TOOL


def test_web_search_tool_definition():
    assert WEB_SEARCH_TOOL["type"] == "web_search_20250305"
    assert WEB_SEARCH_TOOL["name"] == "web_search"


def test_agent_registers_web_search_tool():
    from unittest.mock import MagicMock, patch

    with patch("training_agent.agent.anthropic.Anthropic"):
        from training_agent.agent import Agent

        agent = Agent()
        agent.register_tool(WEB_SEARCH_TOOL)
        assert WEB_SEARCH_TOOL in agent.tools
