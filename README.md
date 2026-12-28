# AgentCore Chatbot

A Bedrock AgentCore chatbot powered by a Strands agent.

## Project Structure

- `src/agents/` - Agent implementations
- `src/orchestrator/` - Swarm orchestration
- `src/tools/` - Shared tools
- `src/utils/` - Utility helpers
- `tests/` - Test suite
- `build/` - Build artifacts

## Getting Started

Use Python 3.10 or newer, create a virtual environment, and install the dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Configure AWS credentials and enable access to the Bedrock model:

```bash
aws configure
```

Start the AgentCore server:

```bash
python src/main.py
```

The server listens on port `8080`. Send a prompt to the `/invocations` endpoint:

```bash
curl -X POST http://localhost:8080/invocations \
  -H "Content-Type: application/json" \
  -d '{"prompt":"Hello, introduce yourself"}'
```

The Strands agent uses `us.amazon.nova-pro-v1:0` by default. Override it with:

```bash
export BEDROCK_MODEL_ID="your-bedrock-model-id"
```
