# import os

# from bedrock_agentcore.runtime import BedrockAgentCoreApp
# from strands import Agent

# app = BedrockAgentCoreApp()


# @app.entrypoint
# def main(payload):
#     prompt = payload.get("prompt", "Say hello in one sentence.")
#     agent = Agent(
#         model=os.environ.get("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0")
#     )
#     response = agent(prompt)
#     return {"result": str(response)}


# if __name__ == "__main__":
#     app.run()

import os
from bedrock_agentcore import BedrockAgentCoreApp
app = BedrockAgentCoreApp()

from strands import Agent # or bring your agent.

@app.entrypoint
async def handler(request):
    prompt = request.get("prompt")
    if not isinstance(prompt, str):
        raise ValueError("prompt must be a string")

    agent = Agent(
        model=os.environ.get("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0")
    )

    async for event in agent.stream_async(prompt):
        yield (event)

app.run()
