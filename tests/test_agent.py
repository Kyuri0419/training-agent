from unittest.mock import MagicMock, patch

from training_agent.agent import Agent


@patch("training_agent.agent.anthropic.Anthropic")
def test_agent_run_end_turn(mock_anthropic_class):
    mock_client = MagicMock()
    mock_anthropic_class.return_value = mock_client

    text_block = MagicMock()
    text_block.type = "text"
    text_block.text = "Hello!"

    mock_response = MagicMock()
    mock_response.stop_reason = "end_turn"
    mock_response.content = [text_block]
    mock_client.messages.create.return_value = mock_response

    agent = Agent()
    result = agent.run("Hi")

    assert result == "Hello!"
