from bedrock_agentcore import BedrockAgentCoreApp
from bedrock_agent import invoke_nova

app = BedrockAgentCoreApp()


@app.entrypoint
def invoke(payload):
    """AgentCore entrypoint - receives prompt and returns Nova response with metrics."""
    prompt = payload.get("prompt", "Hello!")
    result = invoke_nova(prompt)
    return result


if __name__ == "__main__":
    app.run()
