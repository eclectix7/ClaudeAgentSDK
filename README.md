# Claude Agent SDK - Trip Planning Agent

A comprehensive trip planning agent built with the Claude Agent SDK for Python. This project demonstrates both **stateless query()** and **stateful conversational** approaches with Paris travel planning examples.

## Overview

This implementation showcases two interaction modes:

- **Stateless Mode** (`query()`): Independent queries with no memory between calls - perfect for one-off questions
- **Conversational Mode** (`ClaudeSDKClient`): Multi-turn conversations with memory and context retention - ideal for complex planning scenarios

## Prerequisites

1. **Claude Code CLI** - The SDK requires Claude Code CLI to be installed on your system
   - Download from: https://claude.com/claude-code
   - Ensure you're logged in via the CLI before using the SDK

2. **Python 3.8+** - Make sure you have Python installed

## Installation

1. Clone or navigate to this directory:
   ```bash
   cd /home/aeneas/Dev/ai-dev/ClaudeAgentSDK
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Authentication

The SDK uses your existing Claude Code CLI authentication. Before running the examples:

```bash
claude-code login
```

Follow the prompts to authenticate with your Anthropic account.

## Usage

### Stateless Mode (query approach)

**Basic Trip Planner:**

Run a single stateless query:

```bash
python trip_planner.py
```

**Multiple Stateless Examples:**

Run 5 different Paris travel queries (each independent with no memory):

```bash
python examples.py
```

Queries include:
- Must-see attractions for first-time visitors
- 3-day itinerary suggestions
- Best time to visit
- Neighborhood recommendations
- Authentic dining experiences

### Conversational Mode (with memory)

**Simple Conversation:**

Run a basic multi-turn conversation demonstrating memory:

```bash
python conversational_planner.py
```

**Advanced Conversational Examples:**

Run 4 realistic multi-turn trip planning scenarios:

```bash
python conversational_examples.py
```

Scenarios include:
1. **Iterative Refinement** - User adjusts budget, dates, and preferences
2. **Multi-City Planning** - Complex planning with follow-up questions
3. **Personalized Recommendations** - Agent learns user preferences
4. **Itinerary Modification** - Optimizing and adjusting plans

### Custom Usage

**Stateless query:**

```python
from trip_planner import plan_trip
import asyncio

async def main():
    await plan_trip("What are the best cafes in Montmartre?")

asyncio.run(main())
```

**Conversational with memory:**

```python
from conversational_planner import ConversationalTripPlanner
import asyncio

async def main():
    planner = ConversationalTripPlanner()
    await planner.start_session()

    # Each message remembers previous context
    await planner.send_message("Plan a trip to Paris")
    await planner.send_message("Make it budget-friendly")  # Remembers Paris
    await planner.send_message("Focus on museums")  # Remembers both

    await planner.end_session()

asyncio.run(main())
```

## Project Structure

```
ClaudeAgentSDK/
├── trip_planner.py              # Stateless agent (query approach)
├── examples.py                  # Stateless Paris travel examples
├── conversational_planner.py    # Conversational agent (with memory)
├── conversational_examples.py   # Multi-turn conversation scenarios
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git ignore rules
├── README.md                    # This file
├── docs/                        # Detailed documentation
│   └── agent-overview.md
└── .claude/
    └── tasks/
        └── task-log.md          # Implementation tracking
```

## Key Concepts

### Stateless vs Conversational

**Stateless Mode** (`query()` function):

- ✅ Each query is completely independent
- ✅ No memory between calls
- ✅ Best for one-off questions and simple tasks
- ✅ Simpler implementation
- ✅ Lower overhead

**Conversational Mode** (`ClaudeSDKClient`):

- ✅ Maintains memory across multiple turns
- ✅ Agent remembers previous messages
- ✅ Best for complex, multi-step planning
- ✅ Natural conversational flow
- ✅ Context-aware responses

**When to use each:**

- Use **stateless** for: Quick questions, independent tasks, simple lookups
- Use **conversational** for: Trip planning, iterative refinement, personalized recommendations

### Configuration Options

The agent is configured with:

```python
ClaudeAgentOptions(
    allowed_tools=["Read"],        # Minimal tools for basic queries
    permission_mode='acceptEdits', # Auto-accept to avoid prompts
    cwd="/path/to/project"        # Working directory
)
```

## Next Steps

Future enhancements planned:
- ✅ Memory using `ClaudeSDKClient` for conversational experiences (COMPLETED)
- Implement custom tools for travel data retrieval (flight search, hotel recommendations)
- Add MCP server integration for real-time travel information
- Create interactive CLI interface with user input prompts
- Add persistence for saving/loading conversation sessions

## Documentation

For detailed information, see:
- [Agent Overview](docs/agent-overview.md) - Comprehensive agent documentation
- [Claude Agent SDK Docs](https://docs.claude.com/en/api/agent-sdk/python) - Official SDK documentation

## Troubleshooting

### CLINotFoundError
If you get this error, install Claude Code CLI from https://claude.com/claude-code

### Authentication Issues
Run `claude-code login` to authenticate with your Anthropic account

### asyncio Warnings
Ensure you don't break early from message iteration loops to prevent cleanup issues

## License

This project is for educational and demonstration purposes.
