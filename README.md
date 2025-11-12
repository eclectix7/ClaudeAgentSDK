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

### Custom Tools (Weather & Task Management)

**Run tool demonstrations:**

Test both custom tools with practical examples:

```bash
python example_with_tools.py
```

This demonstrates:
1. **Weather Tool** - Live weather forecasts from yr.no API
2. **Task Manager** - SQLite-based trip planning task management
3. **Combined Workflow** - Using both tools together

**Using the Weather Tool:**

```python
from tools import get_weather, get_weather_summary
import asyncio

async def main():
    # Get detailed weather data
    weather = await get_weather(latitude=48.8566, longitude=2.3522)
    print(weather['current_weather'])

    # Or get a human-readable summary
    summary = await get_weather_summary(48.8566, 2.3522, "Paris")
    print(summary)

asyncio.run(main())
```

**Using the Task Manager:**

```python
from tools import TaskManager
import asyncio

async def main():
    # Initialize task manager
    task_manager = TaskManager()
    await task_manager.initialize_database()

    # Create a task
    task_id = await task_manager.create_task(
        title="Book hotel in Paris",
        description="Find hotel near museums",
        priority="high",
        due_date="2025-06-01"
    )

    # List all tasks
    tasks = await task_manager.list_tasks()

    # Update task status
    await task_manager.update_task(task_id, status='in_progress')

    # Mark complete
    await task_manager.mark_complete(task_id)

asyncio.run(main())
```

## Project Structure

```
ClaudeAgentSDK/
├── trip_planner.py              # Stateless agent (query approach)
├── examples.py                  # Stateless Paris travel examples
├── conversational_planner.py    # Conversational agent (with memory)
├── conversational_examples.py   # Multi-turn conversation scenarios
├── example_with_tools.py        # Custom tools demonstration
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git ignore rules
├── README.md                    # This file
├── tools/                       # Custom tools package
│   ├── __init__.py             # Tool exports
│   ├── weather_tool.py         # yr.no weather API integration
│   └── task_manager.py         # SQLite task management
├── data/                        # Runtime data directory
│   └── trip_tasks.db           # SQLite database (created at runtime)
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
- ✅ Implement custom tools for travel data (weather forecasts, task management) (COMPLETED)
- Add more custom tools (flight search, hotel recommendations)
- Add MCP server integration for real-time travel information
- Create interactive CLI interface with user input prompts
- Add persistence for saving/loading conversation sessions

## Custom Tools

### Weather Tool

The weather tool integrates with the **yr.no API** (Norwegian Meteorological Institute) to provide weather forecasts for any location worldwide.

**Features:**
- Fetch current weather and 24-hour forecasts
- Automatic coordinate validation (max 4 decimal places per API requirements)
- Proper User-Agent identification (required by yr.no terms)
- Comprehensive error handling for API edge cases
- Human-readable weather summaries

**API Requirements:**
- No API key needed (free public API)
- Must include proper User-Agent header with contact info
- Coordinates limited to 4 decimal precision
- Rate limiting via HTTP caching headers

### Task Manager

The task manager provides SQLite-based task tracking for organizing trip planning activities.

**Features:**
- Create, read, update, delete (CRUD) operations for tasks
- Task priorities (low, medium, high)
- Task statuses (pending, in_progress, completed)
- Due date tracking
- Automatic timestamps for creation, updates, and completion
- Filter tasks by status
- Get task count summaries

**Database Schema:**
- Lightweight SQLite database (no server required)
- Stored in `data/trip_tasks.db`
- Full async support with aiosqlite
- Automatic database initialization on first use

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
