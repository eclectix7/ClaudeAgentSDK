"""
Conversational Trip Planning Examples - Multi-Turn Scenarios

This module demonstrates realistic multi-turn conversational scenarios
for trip planning using ClaudeSDKClient with memory. Each example shows
how the agent maintains context and builds upon previous exchanges.

These examples illustrate the power of stateful conversations compared
to the stateless query() approach.
"""

from conversational_planner import ConversationalTripPlanner
import asyncio


async def example_iterative_refinement():
    """
    Example 1: Iterative Trip Refinement

    Demonstrates how a user can iteratively refine their trip plans
    by adjusting budget, dates, and preferences across multiple turns.
    The agent remembers all previous context.
    """
    print("\n" + "#"*70)
    print("# EXAMPLE 1: Iterative Trip Refinement")
    print("#"*70)
    print("\nScenario: User refines their Paris trip plan through conversation")
    print("#"*70 + "\n")

    planner = ConversationalTripPlanner()
    await planner.start_session()

    try:
        # Turn 1: Initial trip request
        await planner.send_message(
            "I want to plan a 5-day trip to Paris in spring. My budget is $3000. "
            "What would you recommend?"
        )
        await asyncio.sleep(1)

        # Turn 2: Budget adjustment (agent should remember the trip details)
        await planner.send_message(
            "Actually, I need to reduce my budget to $2000. Can you adjust the recommendations?"
        )
        await asyncio.sleep(1)

        # Turn 3: Date change (agent should remember both budget and previous discussions)
        await planner.send_message(
            "I just realized I can only go in late summer instead. Does that change anything?"
        )
        await asyncio.sleep(1)

        # Turn 4: Specific preference (building on all previous context)
        await planner.send_message(
            "I'm particularly interested in art museums. Can you prioritize those in the itinerary?"
        )

        planner.display_conversation_summary()

    finally:
        await planner.end_session()


async def example_multi_city_planning():
    """
    Example 2: Multi-City Planning with Follow-ups

    Shows how the agent handles complex multi-city planning with
    follow-up questions, maintaining context about each destination.
    """
    print("\n" + "#"*70)
    print("# EXAMPLE 2: Multi-City Planning with Follow-ups")
    print("#"*70)
    print("\nScenario: Planning a multi-city European trip with detailed questions")
    print("#"*70 + "\n")

    planner = ConversationalTripPlanner()
    await planner.start_session()

    try:
        # Turn 1: Multi-city inquiry
        await planner.send_message(
            "I'm planning a 10-day trip to Europe visiting Paris, Amsterdam, and Berlin. "
            "How should I split my time between these cities?"
        )
        await asyncio.sleep(1)

        # Turn 2: Specific city question (agent should remember the multi-city context)
        await planner.send_message(
            "What are the must-see attractions in Amsterdam from that plan?"
        )
        await asyncio.sleep(1)

        # Turn 3: Transportation question (referencing multiple cities)
        await planner.send_message(
            "What's the best way to travel between these three cities?"
        )
        await asyncio.sleep(1)

        # Turn 4: Accommodation follow-up
        await planner.send_message(
            "Which neighborhoods would you recommend for staying in each city?"
        )

        planner.display_conversation_summary()

    finally:
        await planner.end_session()


async def example_personalized_recommendations():
    """
    Example 3: Personalized Recommendations Based on Preferences

    Demonstrates how the agent learns user preferences throughout
    the conversation and tailors recommendations accordingly.
    """
    print("\n" + "#"*70)
    print("# EXAMPLE 3: Personalized Recommendations")
    print("#"*70)
    print("\nScenario: Agent learns preferences and personalizes suggestions")
    print("#"*70 + "\n")

    planner = ConversationalTripPlanner()
    await planner.start_session()

    try:
        # Turn 1: Initial request with some preferences
        await planner.send_message(
            "I'm visiting Paris for the first time. I love food and history, "
            "but I'm not interested in shopping or nightlife."
        )
        await asyncio.sleep(1)

        # Turn 2: More specific preferences
        await planner.send_message(
            "I prefer small local restaurants over fancy dining. Any specific places you'd recommend?"
        )
        await asyncio.sleep(1)

        # Turn 3: Activity preferences
        await planner.send_message(
            "I also enjoy walking tours. Are there any historical walking tours that "
            "would fit my interests?"
        )
        await asyncio.sleep(1)

        # Turn 4: Time-specific question (agent should apply all learned preferences)
        await planner.send_message(
            "Based on everything I've told you, what should I do on my first day?"
        )

        planner.display_conversation_summary()

    finally:
        await planner.end_session()


async def example_itinerary_modification():
    """
    Example 4: Itinerary Modification and Optimization

    Shows how the agent can help modify and optimize an itinerary
    across multiple turns, remembering the current plan and changes.
    """
    print("\n" + "#"*70)
    print("# EXAMPLE 4: Itinerary Modification and Optimization")
    print("#"*70)
    print("\nScenario: User modifies and optimizes their itinerary through conversation")
    print("#"*70 + "\n")

    planner = ConversationalTripPlanner()
    await planner.start_session()

    try:
        # Turn 1: Request initial itinerary
        await planner.send_message(
            "Create a detailed 3-day itinerary for Paris focusing on iconic landmarks."
        )
        await asyncio.sleep(1)

        # Turn 2: Remove an activity
        await planner.send_message(
            "I don't think I'll have time for the Louvre. Can you remove that and "
            "suggest something else for that time slot?"
        )
        await asyncio.sleep(1)

        # Turn 3: Add a new requirement
        await planner.send_message(
            "I just found out I need to attend a meeting near the Latin Quarter on day 2. "
            "Can you reorganize that day's activities?"
        )
        await asyncio.sleep(1)

        # Turn 4: Optimization request
        await planner.send_message(
            "Looking at the updated plan, are there any ways to optimize the routing "
            "to minimize travel time?"
        )

        planner.display_conversation_summary()

    finally:
        await planner.end_session()


async def run_all_conversational_examples():
    """
    Run all conversational examples sequentially.

    This demonstrates the full range of multi-turn conversational
    capabilities with memory and context retention.
    """
    print("\n" + "="*70)
    print(" CONVERSATIONAL TRIP PLANNING EXAMPLES")
    print("="*70)
    print("\nThese examples demonstrate ClaudeSDKClient with memory,")
    print("showing how the agent maintains context across multiple turns.")
    print("="*70)

    # Run each example
    await example_iterative_refinement()
    await asyncio.sleep(2)

    await example_multi_city_planning()
    await asyncio.sleep(2)

    await example_personalized_recommendations()
    await asyncio.sleep(2)

    await example_itinerary_modification()

    # Final summary
    print("\n" + "="*70)
    print(" All conversational examples completed!")
    print("="*70)
    print("\nKey Takeaway: Unlike stateless query() examples, these")
    print("conversations maintained memory and context across all turns,")
    print("enabling natural multi-turn interactions.")
    print("="*70 + "\n")


async def run_single_example(example_num: int = 1):
    """
    Run a single conversational example by number.

    Args:
        example_num: Which example to run (1-4)
    """
    examples = {
        1: example_iterative_refinement,
        2: example_multi_city_planning,
        3: example_personalized_recommendations,
        4: example_itinerary_modification
    }

    if example_num in examples:
        await examples[example_num]()
    else:
        print(f"Invalid example number. Choose between 1 and 4.")


if __name__ == "__main__":
    # Uncomment one of the following:

    # Run all conversational examples (default)
    asyncio.run(run_all_conversational_examples())

    # Or run a single example (faster for testing)
    # asyncio.run(run_single_example(1))
