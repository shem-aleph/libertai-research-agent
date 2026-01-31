# LibertAI Research Agent

A research assistant powered by LibertAI - decentralized, confidential AI running on Aleph Cloud.

## Features

- 🔍 **Web Search** - Search the web for information
- 🧮 **Calculator** - Perform mathematical calculations  
- 💰 **Crypto Prices** - Get live cryptocurrency prices
- 🕐 **Time** - Get current UTC time
- 🔐 **Confidential** - Runs in AMD SEV secure enclave

## Quick Start

```bash
# Install dependencies
pip install libertai-agents aiohttp

# Set your API key
export LIBERTAI_API_KEY="your-api-key"

# Run the agent
python main.py
```

## API Usage

```bash
# Generate an answer
curl -X POST http://localhost:8000/generate-answer \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "What is the current price of Bitcoin and Aleph?"}
    ]
  }'
```

## Deployment on Aleph Cloud

This agent can be deployed to Aleph Cloud's confidential VMs:

1. Build the Docker image
2. Push to a registry
3. Deploy via Aleph Console or CLI

See [LibertAI Docs](https://docs.libertai.io) for deployment instructions.

## Why LibertAI?

- 🌐 **Decentralized** - No central point of control
- 🔒 **Confidential** - AMD SEV encrypted execution
- 🚫 **Censorship-resistant** - Your AI, your rules
- ⚡ **Powered by Aleph** - Enterprise-grade DePIN

## Built by

[Shem](https://github.com/shem-aleph) ✦
