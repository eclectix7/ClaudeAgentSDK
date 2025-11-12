"""
Trip Planning Examples - Paris Travel Queries

This module demonstrates various stateless trip planning queries
using the Claude Agent SDK. Each query is independent with no
memory or context carried between calls.

Run this file to see multiple Paris travel planning examples.
"""

from claude_agent_sdk import query, ClaudeAgentOptions
import asyncio


# Define example Paris trip planning queries
PARIS_EXAMPLES = [
    "What are the must-see attractions in Paris for a first-time visitor?",
    "Suggest a 3-day itinerary for Paris including museums, cafes, and iconic landmarks.",
    "What's the best time of year to visit Paris and why?",
    "Recommend good neighborhoods to stay in Paris for tourists on a moderate budget.",
    "What are some authentic French dining experiences I should try in Paris?",
]


async def run_example_query(query_text: str, example_number: int) -> None:
    """
    Execute a single example query and display the response.

    Args:
        query_text: The travel query to send to the agent
        example_number: The example number for display purposes
    """
    # Configure agent for stateless interactions
    options = ClaudeAgentOptions(
        allowed_tools=["Read"],
        permission_mode='acceptEdits',
        cwd="/home/aeneas/Dev/ai-dev/ClaudeAgentSDK"
    )

    print(f"\n{'#'*70}")
    print(f"# EXAMPLE {example_number}: Stateless Query")
    print(f"{'#'*70}")
    print(f"\nQuery: {query_text}\n")
    print(f"{'-'*70}\n")

    try:
        # Each query() call is completely independent
        # No memory or context from previous queries
        async for message in query(
            prompt=query_text,
            options=options
        ):
            print(message, end='', flush=True)

        print(f"\n\n{'-'*70}")
        print("Note: This was a stateless query - the agent has no memory of this conversation.")
        print(f"{'-'*70}\n")

    except Exception as error:
        print(f"\nError processing example {example_number}: {error}")
        raise


async def run_all_examples():
    """
    Run all Paris travel planning examples sequentially.

    Each example demonstrates a stateless interaction where the agent
    responds to the query with no memory of previous queries.
    """
    print("\n" + "="*70)
    print(" PARIS TRIP PLANNING EXAMPLES - Stateless Query Approach")
    print("="*70)
    print("\nThese examples demonstrate the query() approach where each")
    print("interaction is independent with no memory between calls.")
    print("="*70)

    # Run each example sequentially
    for idx, example_query in enumerate(PARIS_EXAMPLES, start=1):
        await run_example_query(example_query, idx)

        # Add a pause between examples for readability
        if idx < len(PARIS_EXAMPLES):
            await asyncio.sleep(1)

    print("\n" + "="*70)
    print(" All examples completed!")
    print("="*70)
    print("\nKey Takeaway: Each query was stateless - the agent had no")
    print("memory of previous questions. For conversational experiences")
    print("with memory, use ClaudeSDKClient instead of query().")
    print("="*70 + "\n")


async def run_single_example(example_index: int = 0):
    """
    Run a single example by index (useful for testing).

    Args:
        example_index: Index of the example to run (0-based)
    """
    if 0 <= example_index < len(PARIS_EXAMPLES):
        await run_example_query(PARIS_EXAMPLES[example_index], example_index + 1)
    else:
        print(f"Invalid example index. Choose between 0 and {len(PARIS_EXAMPLES) - 1}")


if __name__ == "__main__":
    # Uncomment one of the following:

    # Run all examples (default)
    asyncio.run(run_all_examples())

    # Or run just one example (faster for testing)
    # asyncio.run(run_single_example(0))
