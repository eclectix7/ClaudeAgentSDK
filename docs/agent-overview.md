# Trip Planning Agent - Technical Overview

## Introduction

This document provides a comprehensive overview of the Trip Planning Agent built using the Claude Agent SDK for Python. The agent demonstrates both **stateless** and **conversational** interaction patterns for travel planning.

## Architecture

### Design Philosophy

The agent supports two distinct interaction modes:

**1. Stateless Query Pattern:**

```
User Query → query() Function → Claude Agent → Response
```

No state is maintained between queries, making each interaction fresh and independent.

**2. Conversational Pattern (with Memory):**

```
User Message 1 → ClaudeSDKClient → Response 1
                      ↓ (maintains context)
User Message 2 → ClaudeSDKClient → Response 2 (context-aware)
                      ↓ (maintains context)
User Message 3 → ClaudeSDKClient → Response 3 (context-aware)
```

Context and memory are maintained throughout the conversation session.

### Core Components

#### 1. trip_planner.py

The main module providing the core agent functionality:

```python
async def plan_trip(user_query: str) -> None
```

**Responsibilities:**
- Configure agent options
- Process travel queries
- Stream responses to user
- Handle errors gracefully

**Configuration:**
- Tools: Limited to `Read` for minimal permissions
- Permission Mode: `acceptEdits` for automated execution
- Working Directory: Project root

#### 2. examples.py

Demonstration module with Paris travel examples:

**Key Functions:**
- `run_example_query()` - Execute single query with formatting
- `run_all_examples()` - Run all 5 Paris examples sequentially
- `run_single_example()` - Run specific example by index

**Example Queries:**
1. Must-see attractions for first-time visitors
2. 3-day itinerary with museums, cafes, and landmarks
3. Best time to visit and seasonal considerations
4. Neighborhood recommendations for moderate budget
5. Authentic French dining experiences

#### 3. conversational_planner.py

Conversational agent with memory and context retention:

**Key Class:**
- `ConversationalTripPlanner` - Manages stateful conversations

**Core Methods:**
- `start_session()` - Initialize ClaudeSDKClient
- `send_message(user_message)` - Send message with context retention
- `end_session()` - Close client and cleanup
- `get_conversation_history()` - Retrieve full conversation
- `display_conversation_summary()` - Show conversation overview

**Features:**
- Maintains conversation history across turns
- Context-aware responses
- Session management
- Memory persistence during session

#### 4. conversational_examples.py

Demonstration module with multi-turn conversation scenarios:

**Example Scenarios:**
1. **Iterative Refinement** - User adjusts budget, dates, preferences
2. **Multi-City Planning** - Complex planning with follow-ups
3. **Personalized Recommendations** - Agent learns preferences
4. **Itinerary Modification** - Optimizing and adjusting plans

Each scenario demonstrates:
- Memory retention across multiple turns
- Context-aware responses
- Natural conversational flow
- Ability to reference previous exchanges

## Technical Details

### Stateless Query Approach

**Benefits:**
- Simple implementation
- No memory management
- Each query is independent
- Predictable behavior
- Easy to debug

**Limitations:**
- Cannot reference previous queries
- No conversational flow
- Cannot build context over time
- Each query starts fresh

**When to Use:**
- One-off questions
- Independent tasks
- Batch processing
- Simple Q&A scenarios

### Conversational Approach

**Benefits:**
- Maintains context across turns
- Natural conversational flow
- Can reference previous exchanges
- Builds understanding over time
- Personalized responses based on history

**Implementation:**
- Uses `ClaudeSDKClient` instead of `query()`
- Maintains conversation history
- Session-based architecture
- Context retention throughout session

**Limitations:**
- More complex implementation
- Requires session management
- Higher memory usage
- Must explicitly close sessions

**When to Use:**
- Multi-step planning
- Iterative refinement
- Personalized recommendations
- Complex conversations requiring context

**Code Example:**

```python
planner = ConversationalTripPlanner()
await planner.start_session()

# Turn 1: Initial request
await planner.send_message("Plan a trip to Paris")

# Turn 2: Agent remembers Paris context
await planner.send_message("Make it budget-friendly")

# Turn 3: Agent remembers both Paris and budget
await planner.send_message("Focus on art museums")

await planner.end_session()
```

### Agent Configuration

#### ClaudeAgentOptions Parameters

```python
options = ClaudeAgentOptions(
    allowed_tools=["Read"],
    permission_mode='acceptEdits',
    cwd="/home/aeneas/Dev/ai-dev/ClaudeAgentSDK"
)
```

**Parameter Explanations:**

- **allowed_tools**: Restricts which tools the agent can use
  - `["Read"]` - Only allow reading files
  - Prevents unintended modifications
  - Minimal permissions for security

- **permission_mode**: Controls approval workflow
  - `acceptEdits` - Automatically approve tool usage
  - `prompt` - Ask for approval (not used here)
  - `reject` - Deny all tool usage

- **cwd**: Working directory for file operations
  - Sets context for relative paths
  - Defaults to current directory if not specified

### Async/Await Pattern

The SDK uses async Python for efficient I/O:

```python
async for message in query(prompt=user_query, options=options):
    print(message, end='', flush=True)
```

**Key Points:**
- Messages stream as they're generated
- Don't break early from iteration (causes asyncio warnings)
- Use `asyncio.run()` to execute async functions

## Error Handling

### Common Errors

#### CLINotFoundError
```python
try:
    async for message in query(...):
        ...
except CLINotFoundError:
    print("Install Claude Code CLI from https://claude.com/claude-code")
```

**Cause:** Claude Code CLI not installed or not in PATH

**Solution:** Install CLI and ensure it's accessible

#### ProcessError
**Cause:** Error during agent execution

**Solution:** Check logs and verify configuration

#### CLIJSONDecodeError
**Cause:** Invalid response from CLI

**Solution:** Update CLI to latest version

## Best Practices

### 1. Tool Permissions

```python
# Good: Specific tools only
allowed_tools=["Read", "Grep"]

# Avoid: Overly permissive
allowed_tools=["*"]  # Allows all tools
```

### 2. Error Handling

Always wrap queries in try-except:

```python
try:
    async for message in query(...):
        print(message, end='', flush=True)
except Exception as error:
    print(f"Error: {error}")
    raise
```

### 3. Message Streaming

Complete the full iteration:

```python
# Good
async for message in query(...):
    print(message, end='', flush=True)

# Avoid
async for message in query(...):
    print(message)
    break  # Don't break early!
```

### 4. Configuration Reuse

Define options once for consistency:

```python
options = ClaudeAgentOptions(...)

# Reuse for multiple queries
await query(prompt1, options=options)
await query(prompt2, options=options)
```

## Future Enhancements

### ✅ Phase 2: Memory & Context (COMPLETED)

Implemented using `ClaudeSDKClient` for stateful conversations:

```python
from conversational_planner import ConversationalTripPlanner

planner = ConversationalTripPlanner()
await planner.start_session()

await planner.send_message("Plan a Paris trip")
# Agent remembers context
await planner.send_message("Add museums to day 2")

await planner.end_session()
```

**Files:**
- `conversational_planner.py` - Core conversational agent
- `conversational_examples.py` - 4 multi-turn scenarios

### Phase 3: Custom Tools

Implement travel-specific tools:

```python
options = ClaudeAgentOptions(
    custom_tools=[
        FlightSearchTool(),
        HotelRecommendationTool(),
        WeatherCheckTool()
    ]
)
```

### Phase 4: MCP Integration

Connect to travel data servers:

```python
options = ClaudeAgentOptions(
    mcp_servers={
        "travel-data": {
            "command": "npx",
            "args": ["travel-mcp-server"]
        }
    }
)
```

## Stateless vs Conversational: Comparison

### Feature Comparison

| Feature | Stateless (query) | Conversational (ClaudeSDKClient) |
|---------|------------------|----------------------------------|
| **Memory** | None | Full conversation history |
| **Context** | No context between calls | Context maintained |
| **Implementation** | Simple, single function | Class-based, session management |
| **Use Case** | One-off questions | Multi-turn planning |
| **Overhead** | Low | Higher (memory + session) |
| **Setup** | Minimal | Requires start/end session |
| **Best For** | Quick queries, batch tasks | Complex conversations |

### Decision Matrix

**Choose Stateless when:**
- Answering independent questions
- Batch processing multiple unrelated queries
- No need for conversation history
- Simpler implementation preferred
- Lower resource usage needed

**Choose Conversational when:**
- Planning requires multiple steps
- User iterates and refines requests
- Context from earlier messages needed
- Personalization based on preferences
- Natural dialogue flow desired

### Example Scenarios

**Good for Stateless:**
```python
# Quick fact lookup
await plan_trip("What currency does France use?")

# Independent comparison
await plan_trip("Compare Paris vs Rome for art lovers")
```

**Good for Conversational:**
```python
planner = ConversationalTripPlanner()
await planner.start_session()

# Building context over multiple turns
await planner.send_message("I want to visit Paris")
await planner.send_message("I have $2000 budget")  # Remembers Paris
await planner.send_message("Actually make it $1500")  # Remembers both
await planner.send_message("What can I do on day 1?")  # Uses all context

await planner.end_session()
```

## Performance Considerations

### Query Latency

- Each query creates new session (stateless overhead)
- Network latency to Claude API
- Response streaming reduces perceived latency

### Optimization Tips

1. **Batch independent queries** in parallel
2. **Reuse configuration** objects
3. **Use specific tools** instead of wildcard permissions
4. **Stream output** for responsive UX

## Security Considerations

### Tool Permissions

- Minimize allowed tools
- Use `Read` only when possible
- Avoid `Write`, `Bash`, `Edit` unless necessary

### Environment Variables

- Never commit `.env` files
- Use `.gitignore` for sensitive data
- Store API keys securely

### Working Directory

- Set explicit `cwd` for predictability
- Avoid parent directory access
- Validate file paths when using tools

## Debugging

### Enable Verbose Logging

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Inspect Messages

```python
async for message in query(...):
    print(f"Message type: {type(message)}")
    print(f"Content: {message}")
```

### Check CLI Status

```bash
claude-code --version
claude-code status
```

## Conclusion

This trip planning agent demonstrates the fundamentals of the Claude Agent SDK using a stateless query approach. It provides a solid foundation for building more complex agents with memory, custom tools, and external integrations.

For questions or issues, refer to:
- [Official SDK Documentation](https://docs.claude.com/en/api/agent-sdk/python)
- [GitHub Issues](https://github.com/anthropics/claude-code/issues)
- Project README.md
