"""
Trip Planning Agent using Claude Agent SDK

This module provides a stateless trip planning agent that responds to
travel-related queries using the Claude Agent SDK's query() approach.

Note: This implementation uses stateless interactions - each query is
independent with no memory of previous exchanges.
"""

from claude_agent_sdk import query, ClaudeAgentOptions
import asyncio


async def plan_trip(user_query: str) -> None:
    """
    Process a trip planning query using Claude Agent SDK.

    This function demonstrates the stateless query() approach where each
    call creates a new session with no memory of previous interactions.

    Args:
        user_query: The user's travel-related question or request
    """
    # Configure agent options for stateless trip planning
    # Using minimal tools since we're focused on query responses
    options = ClaudeAgentOptions(
        # Allow only Read tool for accessing any reference materials
        allowed_tools=["Read"],
        # Automatically accept edits to avoid prompts during execution
        permission_mode='acceptEdits',
        # Set working directory to current location
        cwd="/home/aeneas/Dev/ai-dev/ClaudeAgentSDK"
    )

    try:
        print(f"\n{'='*60}")
        print(f"Query: {user_query}")
        print(f"{'='*60}\n")

        # Use query() for stateless interaction
        # Each message is streamed as it's generated
        async for message in query(
            prompt=user_query,
            options=options
        ):
            print(message, end='', flush=True)

        print(f"\n\n{'='*60}\n")

    except Exception as error:
        print(f"\nError occurred while processing query: {error}")
        raise


async def main():
    """
    Main function demonstrating basic trip planning queries.

    This demonstrates stateless interactions where each query is
    independent and the agent has no memory between calls.
    """
    # Example: Planning a trip to Paris
    sample_query = "What are the must-see attractions in Paris for a first-time visitor?"

    await plan_trip(sample_query)


if __name__ == "__main__":
    # Run the async main function
    asyncio.run(main())
