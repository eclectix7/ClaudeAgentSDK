# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python-based trip planning agent demonstrating the Claude Agent SDK. The codebase showcases both stateless query patterns and (planned) stateful conversational patterns for building AI agents.

**Core Language:** Python 3.8+
**Main Dependency:** claude-agent-sdk
**Authentication:** Requires Claude Code CLI (`claude-code login`)

## Development Commands

### Setup and Installation

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt
```

### Authentication

```bash
# Login to Claude Code CLI (required before running agents)
claude-code login
```

### Running the Agent

```bash
# Run single stateless query example
python trip_planner.py

# Run all Paris travel examples (5 queries)
python examples.py
```

### Testing Individual Components

```python
# To test a single example from examples.py, modify the __main__ block:
asyncio.run(run_single_example(0))  # Run first example only
```

## Architecture

### Stateless Query Pattern (Current Implementation)

The project uses the `query()` function from claude-agent-sdk for stateless interactions:

```python
from claude_agent_sdk import query, ClaudeAgentOptions

async for message in query(prompt=user_query, options=options):
    print(message, end='', flush=True)
```

**Key Characteristics:**
- Each query is completely independent
- No memory or context between queries
- Simple streaming response pattern
- No session management required

### Agent Configuration Pattern

All agents use `ClaudeAgentOptions` with this structure:

```python
options = ClaudeAgentOptions(
    allowed_tools=["Read"],        # Minimal permissions
    permission_mode='acceptEdits', # Auto-approve tool usage
    cwd="/home/aeneas/Dev/ai-dev/ClaudeAgentSDK"
)
```

**Important Configuration Notes:**
- `allowed_tools`: Keep minimal for security (currently only `["Read"]`)
- `permission_mode`: Set to `'acceptEdits'` to avoid interactive prompts
- `cwd`: Absolute path to project directory

### File Structure

- `trip_planner.py` - Core agent implementation with `plan_trip()` function
- `examples.py` - Paris travel examples demonstrating stateless queries
- `docs/agent-overview.md` - Detailed technical documentation
- `.claude/tasks/task-log.md` - Implementation tracking per user's global rules

## Critical Async/Await Patterns

**IMPORTANT:** The SDK uses async streaming. You MUST:

1. **Complete the full iteration** - Never break early from the async for loop:

```python
# CORRECT
async for message in query(...):
    print(message, end='', flush=True)

# WRONG - causes asyncio warnings
async for message in query(...):
    print(message)
    break  # Don't do this!
```

2. **Use asyncio.run()** for top-level execution:

```python
if __name__ == "__main__":
    asyncio.run(main())
```

## Error Handling Patterns

Always wrap agent queries in try-except blocks:

```python
try:
    async for message in query(prompt=user_query, options=options):
        print(message, end='', flush=True)
except Exception as error:
    print(f"\nError occurred while processing query: {error}")
    raise
```

**Common Errors:**
- `CLINotFoundError`: Claude Code CLI not installed or not in PATH
- `ProcessError`: Error during agent execution
- `CLIJSONDecodeError`: Invalid CLI response (update CLI)

## Code Style and Documentation

The codebase follows these conventions:

1. **Comprehensive docstrings** on all modules and functions
2. **Type hints** for function parameters
3. **Inline comments** explaining the stateless nature of queries
4. **Educational approach** with extensive comments about async patterns

## Future Development (Planned Phase 2)

The task-log.md indicates a planned migration to conversational/stateful patterns:

- **Next Phase:** Use `ClaudeSDKClient` instead of `query()` for memory
- **Goal:** Multi-turn conversations with context retention
- **Files:** `conversational_planner.py` and `conversational_examples.py`

When implementing Phase 2:
- Keep existing stateless examples for comparison
- Use `ClaudeSDKClient` context manager pattern
- Demonstrate clear memory retention across turns

## Security Considerations

1. **Tool Permissions:** Minimize allowed tools (currently only `Read`)
2. **Environment Variables:** Never commit `.env` files (enforced by .gitignore)
3. **Working Directory:** Always set explicit `cwd` in options
4. **Avoid Wildcards:** Don't use `allowed_tools=["*"]`

## Documentation Requirements

Per user's global rules, documentation is maintained in:
- `/docs` folder for detailed technical docs
- `README.md` must reference docs in the documentation section
- `.claude/tasks/task-log.md` tracks implementation progress

## Testing Guidelines

Before running:
1. Ensure Claude Code CLI is installed and authenticated
2. Activate virtual environment
3. Install all dependencies from requirements.txt

After running:
- Verify no asyncio warnings about unclosed generators
- Check that all streamed messages complete fully
- Ensure error messages are printed to terminal (per user's global rules)
