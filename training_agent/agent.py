import anthropic


class Agent:
    def __init__(self, model: str = "claude-sonnet-4-6", system: str = "You are a helpful assistant."):
        self.client = anthropic.Anthropic()
        self.model = model
        self.system = system
        self.tools: list[dict] = []

    def register_tool(self, tool: dict) -> None:
        self.tools.append(tool)

    def run(self, prompt: str) -> str:
        messages = [{"role": "user", "content": prompt}]

        while True:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=4096,
                system=self.system,
                tools=self.tools or anthropic.NOT_GIVEN,
                messages=messages,
            )

            if response.stop_reason == "end_turn":
                return next(
                    block.text
                    for block in response.content
                    if block.type == "text"
                )

            if response.stop_reason == "tool_use":
                messages.append({"role": "assistant", "content": response.content})
                tool_results = []
                for block in response.content:
                    if block.type == "tool_use":
                        result = self._dispatch_tool(block.name, block.input)
                        tool_results.append({
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": str(result),
                        })
                messages.append({"role": "user", "content": tool_results})

    def _dispatch_tool(self, name: str, inputs: dict) -> object:
        raise NotImplementedError(f"Tool not registered: {name}")
