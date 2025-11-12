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

## Custom Tools

### Overview

The trip planning agent includes two custom tools that extend its capabilities beyond basic query responses:

1. **Weather Tool** - Real-time weather forecasts from yr.no API
2. **Task Manager** - SQLite-based task management system

These tools demonstrate how to integrate external APIs and local databases with the Claude Agent SDK.

### Weather Tool Architecture

#### Purpose

Fetch weather forecasts for travel destinations to help users make informed planning decisions.

#### Implementation

**File:** `tools/weather_tool.py`

**Key Components:**

```python
async def get_weather(latitude: float, longitude: float) -> Dict
    """Fetch weather forecast from yr.no API"""

async def get_weather_summary(latitude: float, longitude: float,
                              location_name: Optional[str] = None) -> str
    """Get human-readable weather summary"""

def validate_coordinates(lat: float, lon: float) -> Tuple[float, float]
    """Validate and truncate coordinates to 4 decimals"""
```

#### API Integration

**Provider:** yr.no (Norwegian Meteorological Institute)

**Endpoint:** `https://api.met.no/weatherapi/locationforecast/2.0/compact`

**Requirements:**
- User-Agent header with contact information (required)
- Coordinates with max 4 decimal places
- Respect caching headers (Expires, If-Modified-Since)

**Error Handling:**
- `403 Forbidden` - Invalid or missing User-Agent
- `422 Unprocessable Entity` - Location not covered by service
- Network errors handled with graceful fallback

#### Data Structure

**Response Format:**

```python
{
    'location': {'lat': 48.8566, 'lon': 2.3522},
    'current_weather': {
        'temperature': 15.2,
        'humidity': 75.0,
        'wind_speed': 4.5,
        'timestamp': '2025-01-15T14:00:00Z'
    },
    'forecast': [
        {
            'time': '2025-01-15T15:00:00Z',
            'temperature': 15.5,
            'precipitation': 0.2,
            'wind_speed': 4.8,
            'symbol_code': 'partlycloudy_day'
        },
        # ... 23 more hourly entries
    ],
    'updated_at': '2025-01-15T14:00:00Z'
}
```

#### Usage Example

```python
from tools import get_weather, get_weather_summary

# Detailed weather data
weather = await get_weather(latitude=48.8566, longitude=2.3522)
print(f"Temperature: {weather['current_weather']['temperature']}°C")

# Human-readable summary
summary = await get_weather_summary(48.8566, 2.3522, "Paris")
print(summary)
# Output:
# Weather for Paris:
# Temperature: 15.2°C
# Humidity: 75.0%
# Wind Speed: 4.5 m/s
```

### Task Manager Architecture

#### Purpose

Organize trip planning activities with task tracking, priorities, and due dates.

#### Implementation

**File:** `tools/task_manager.py`

**Key Class:** `TaskManager`

**Core Methods:**

```python
class TaskManager:
    async def initialize_database()
        """Create database schema if needed"""

    async def create_task(title, description, priority, due_date) -> int
        """Create new task, return ID"""

    async def list_tasks(status: Optional[str]) -> List[Dict]
        """List all tasks, optionally filtered"""

    async def get_task(task_id: int) -> Optional[Dict]
        """Get single task by ID"""

    async def update_task(task_id: int, **kwargs) -> bool
        """Update task fields"""

    async def mark_complete(task_id: int) -> bool
        """Mark task as completed"""

    async def delete_task(task_id: int) -> bool
        """Delete task (requires confirmation)"""

    async def get_task_count() -> Dict[str, int]
        """Get counts by status"""
```

#### Database Schema

**Table:** `trip_tasks`

```sql
CREATE TABLE trip_tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    status TEXT NOT NULL DEFAULT 'pending',
    priority TEXT DEFAULT 'medium',
    due_date TEXT,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    completed_at TEXT
);
```

**Status Values:** `pending`, `in_progress`, `completed`

**Priority Values:** `low`, `medium`, `high`

**Timestamps:** All in ISO 8601 format (UTC)

#### Features

**CRUD Operations:**
- Create tasks with title, description, priority, due date
- Read single task or list all tasks
- Update any task field
- Delete tasks (should confirm with user first)

**Task Management:**
- Filter by status (pending, in_progress, completed)
- Track completion timestamps
- Automatic updated_at timestamps
- Get task count summaries

**Data Persistence:**
- SQLite database at `data/trip_tasks.db`
- Created automatically on first use
- Survives agent restarts
- No external database server needed

#### Usage Example

```python
from tools import TaskManager

# Initialize
task_manager = TaskManager()
await task_manager.initialize_database()

# Create task
task_id = await task_manager.create_task(
    title="Book Paris hotel",
    description="Find hotel near Eiffel Tower",
    priority="high",
    due_date="2025-06-01"
)

# Update status
await task_manager.update_task(task_id, status='in_progress')

# List pending tasks
pending = await task_manager.list_tasks(status='pending')
for task in pending:
    print(f"#{task['id']}: {task['title']}")

# Mark complete
await task_manager.mark_complete(task_id)

# Get summary
counts = await task_manager.get_task_count()
print(f"Total: {counts['total']}, Completed: {counts['completed']}")
```

### Combined Workflow Example

The `example_with_tools.py` file demonstrates using both tools together:

```python
# Check weather for destination
weather = await get_weather(48.8566, 2.3522)  # Paris
temp = weather['current_weather']['temperature']

# Create weather-appropriate task
task_manager = TaskManager()
await task_manager.initialize_database()

if temp < 15:
    await task_manager.create_task(
        title="Pack warm clothing",
        description=f"Temperature is {temp}°C",
        priority="medium"
    )
else:
    await task_manager.create_task(
        title="Pack light clothing",
        description=f"Temperature is {temp}°C",
        priority="medium"
    )
```

### Tool Integration Patterns

#### Async/Await Consistency

Both tools use async patterns to match the SDK's async nature:

```python
# All tool functions are async
weather = await get_weather(lat, lon)
task_id = await task_manager.create_task(title)
```

#### Error Handling

All tools print errors to terminal per project conventions:

```python
try:
    weather = await get_weather(lat, lon)
except Exception as error:
    print(f"Error fetching weather: {error}")
    raise
```

#### Type Hints

All functions include comprehensive type hints:

```python
async def get_weather(latitude: float, longitude: float) -> Dict
async def create_task(title: str, description: Optional[str] = None) -> int
```

#### Documentation

All tools include:
- Module-level docstrings explaining purpose
- Function-level docstrings with Args, Returns, Raises
- Inline comments for complex logic
- Usage examples in docstrings

### Dependencies

**Added to requirements.txt:**

```txt
aiohttp>=3.9.0      # HTTP client for weather API
aiosqlite>=0.19.0   # Async SQLite for task management
```

Both dependencies chosen for:
- Async support matching SDK patterns
- Minimal external requirements
- Well-maintained and stable
- Good documentation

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

This trip planning agent demonstrates the fundamentals of the Claude Agent SDK with:

1. **Stateless Query Pattern** - Simple, independent queries using `query()`
2. **Conversational Pattern** - Multi-turn conversations with memory using `ClaudeSDKClient`
3. **Custom Tools** - External API integration (weather) and local database (task management)

The implementation showcases:
- Async/await patterns throughout
- Proper error handling and logging
- Type hints and comprehensive documentation
- Real-world integrations (yr.no API, SQLite)
- Scalable architecture for adding more tools

This provides a solid foundation for building production-ready travel planning agents with additional features like flight search, hotel recommendations, and MCP server integration.

For questions or issues, refer to:
- [Official SDK Documentation](https://docs.claude.com/en/api/agent-sdk/python)
- [GitHub Issues](https://github.com/anthropics/claude-code/issues)
- Project README.md
