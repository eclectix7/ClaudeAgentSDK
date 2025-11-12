"""
Autonomous Trip Planning Agent using Claude Agent SDK.

This module demonstrates a fully autonomous agent pattern where the agent works
toward goals independently without asking questions. Unlike conversational agents
that iterate with the user, this autonomous agent:

1. Receives comprehensive preferences upfront (TripPreferences dataclass)
2. Makes all decisions independently based on provided information
3. Uses tools (WebFetch, Write) autonomously with permission_mode='acceptEdits'
4. Produces a deliverable (trip plan markdown file) as the completion criterion
5. Requires ZERO user interaction during execution

Key Pattern: Autonomous Goal-Driven Execution
- User provides ALL information upfront
- Agent researches using WebFetch
- Agent creates comprehensive trip plan
- Agent writes final document
- Task complete when file is saved

Example Usage:
    python autonomous_trip_planner.py

Architecture:
- TripPreferences: Structured input with all required fields
- build_autonomous_prompt(): Converts preferences to directive query
- plan_trip_autonomous(): Executes agent with full tool access
"""

import asyncio
import os
from dataclasses import dataclass
from typing import List

from claude_agent_sdk import query, ClaudeAgentOptions


@dataclass
class TripPreferences:
    """
    Comprehensive trip preferences for autonomous planning.

    All fields are required to ensure the agent has complete information
    and never needs to ask clarifying questions.

    Attributes:
        destination: City/country (e.g., "Tokyo, Japan")
        start_date: Trip start date in ISO format (e.g., "2025-06-15")
        end_date: Trip end date in ISO format (e.g., "2025-06-22")
        budget: Total budget in USD
        travelers: Number of travelers
        interests: List of interests (e.g., ["food", "culture", "history"])
        accommodation_type: Preferred lodging (e.g., "hotel", "hostel", "airbnb")
        dietary_restrictions: List of restrictions (e.g., ["vegetarian", "gluten-free"])
        pace: Trip pace (e.g., "relaxed", "moderate", "packed")
        transportation_preference: Transport mode (e.g., "public transport", "car rental")
    """
    destination: str
    start_date: str
    end_date: str
    budget: int
    travelers: int
    interests: List[str]
    accommodation_type: str
    dietary_restrictions: List[str]
    pace: str
    transportation_preference: str


def build_autonomous_prompt(preferences: TripPreferences) -> str:
    """
    Build a comprehensive autonomous query from trip preferences.

    This function converts structured TripPreferences into a detailed query
    that provides the agent with all necessary information to work autonomously.
    The prompt explicitly instructs the agent to:
    - NOT ask questions
    - Research using WebFetch
    - Create a comprehensive plan
    - Save to a specific file

    Args:
        preferences: TripPreferences dataclass with complete user input

    Returns:
        Structured query string for the autonomous agent
    """
    # Create clean filename slug from destination
    destination_slug = preferences.destination.lower().replace(' ', '_').replace(',', '')
    filename = f"trip_plan_{destination_slug}_{preferences.start_date}.md"

    # Format dietary restrictions (handle empty list)
    dietary = ', '.join(preferences.dietary_restrictions) if preferences.dietary_restrictions else 'None'

    return f"""Create a comprehensive trip plan with these preferences:

Destination: {preferences.destination}
Dates: {preferences.start_date} to {preferences.end_date}
Budget: ${preferences.budget} USD
Travelers: {preferences.travelers} person(s)

Interests: {', '.join(preferences.interests)}
Accommodation preference: {preferences.accommodation_type}
Dietary restrictions: {dietary}
Preferred pace: {preferences.pace}
Transportation preference: {preferences.transportation_preference}

IMPORTANT INSTRUCTIONS:
- Work AUTONOMOUSLY - do NOT ask me any questions
- ALL necessary information has been provided above
- Use WebFetch to research destinations, attractions, restaurants, and hotels
- Create a COMPLETE day-by-day itinerary
- Save the final plan to '{filename}' in the current directory

REQUIRED SECTIONS in the trip plan:
1. Trip Overview (destination, dates, budget, number of travelers)
2. Day-by-Day Detailed Itinerary
3. Accommodation Recommendations (3-5 options with pros/cons)
4. Restaurant Suggestions (2-3 per day, matching dietary restrictions)
5. Activity Recommendations (3-4 per day, matching interests)
6. Transportation Details
7. Budget Breakdown
8. Packing Suggestions and Travel Tips

RESEARCH SCOPE (to prevent over-researching):
- Maximum 3-5 accommodation options
- 2-3 restaurants per day
- 3-4 activities per day
- Focus on quality over quantity

DECISION MAKING PRIORITIES:
1. Stay within budget constraints (highest priority)
2. Match recommendations to stated interests
3. Respect dietary restrictions completely
4. Consider preferred pace when scheduling
5. Document any trade-offs made

Begin researching and creating the trip plan now. Your task is COMPLETE when you have written the comprehensive trip plan to the file.
"""


async def plan_trip_autonomous(preferences: TripPreferences) -> str:
    """
    Execute autonomous trip planning with full tool access.

    This function demonstrates the autonomous agent pattern:
    1. Builds comprehensive prompt from preferences
    2. Configures agent with WebFetch and Write tools
    3. Sets permission_mode='acceptEdits' for zero user interaction
    4. Executes agent streaming
    5. Returns path to generated trip plan file

    The agent works completely independently from start to finish.

    Args:
        preferences: Complete TripPreferences structure with all required fields

    Returns:
        Path to the generated trip plan markdown file

    Raises:
        Exception: If agent execution fails or tools are not available

    Example:
        preferences = TripPreferences(
            destination="Tokyo, Japan",
            start_date="2025-06-15",
            end_date="2025-06-22",
            budget=3000,
            travelers=2,
            interests=["food", "culture", "technology"],
            accommodation_type="hotel",
            dietary_restrictions=["vegetarian"],
            pace="moderate",
            transportation_preference="public transport"
        )

        output_file = await plan_trip_autonomous(preferences)
        print(f"Trip plan created: {output_file}")
    """
    # Build the comprehensive autonomous prompt
    user_query = build_autonomous_prompt(preferences)

    # Configure agent options for full autonomy
    # CRITICAL: permission_mode='acceptEdits' allows tools without user approval
    options = ClaudeAgentOptions(
        allowed_tools=["WebFetch", "WebSearch", "Write", "Read"],  # Tools for research and file creation
        permission_mode='acceptEdits',  # No user interaction required
        cwd=os.path.abspath(os.path.dirname(__file__))  # Work in script directory
    )

    # Display execution status
    print("=" * 80)
    print("🤖 AUTONOMOUS TRIP PLANNING AGENT")
    print("=" * 80)
    print(f"\n📍 Destination: {preferences.destination}")
    print(f"📅 Dates: {preferences.start_date} to {preferences.end_date}")
    print(f"💰 Budget: ${preferences.budget} USD")
    print(f"👥 Travelers: {preferences.travelers}")
    print(f"🎯 Interests: {', '.join(preferences.interests)}")
    print(f"🏨 Accommodation: {preferences.accommodation_type}")
    print(f"🍽️  Dietary: {', '.join(preferences.dietary_restrictions) if preferences.dietary_restrictions else 'None'}")
    print(f"⏱️  Pace: {preferences.pace}")
    print(f"🚇 Transport: {preferences.transportation_preference}")
    print("\n" + "=" * 80)
    print("Agent is working autonomously (no user input required)...")
    print("=" * 80 + "\n")

    try:
        # Execute the autonomous agent
        # The agent will stream its thinking and actions as it works
        async for message in query(prompt=user_query, options=options):
            print(message, end='', flush=True)

        # Calculate expected filename
        destination_slug = preferences.destination.lower().replace(' ', '_').replace(',', '')
        expected_file = f"trip_plan_{destination_slug}_{preferences.start_date}.md"

        # Display completion status
        print("\n\n" + "=" * 80)
        print("✅ AUTONOMOUS PLANNING COMPLETE!")
        print("=" * 80)
        print(f"📄 Trip plan saved to: {expected_file}")
        print("=" * 80 + "\n")

        return expected_file

    except Exception as error:
        # Log error to terminal per user requirements
        print("\n\n" + "=" * 80)
        print("❌ ERROR DURING AUTONOMOUS PLANNING")
        print("=" * 80)
        print(f"Error: {error}")
        print("=" * 80 + "\n")
        raise


async def main():
    """
    Demonstrate autonomous trip planning with comprehensive preferences.

    This example shows a 7-day Tokyo trip for 2 travelers with:
    - Moderate budget ($3000)
    - Interests in food, culture, history, technology, and gardens
    - Vegetarian dietary restrictions
    - Moderate pace
    - Public transportation preference

    The agent will autonomously:
    1. Research Tokyo attractions, restaurants, and hotels using WebFetch
    2. Create a day-by-day itinerary matching the interests
    3. Find vegetarian-friendly restaurants
    4. Recommend hotels within budget
    5. Plan moderate-paced days (not too rushed)
    6. Include public transport details
    7. Write comprehensive trip plan to markdown file
    """
    print("\n🌏 AUTONOMOUS TRIP PLANNER - TOKYO EXAMPLE\n")

    # Example: 7-day Tokyo trip with comprehensive preferences
    tokyo_preferences = TripPreferences(
        destination="Tokyo, Japan",
        start_date="2025-06-15",
        end_date="2025-06-22",
        budget=3000,
        travelers=2,
        interests=["food", "culture", "history", "technology", "gardens"],
        accommodation_type="hotel",
        dietary_restrictions=["vegetarian"],
        pace="moderate",
        transportation_preference="public transport"
    )

    # Execute autonomous planning
    # The agent will work completely independently from this point
    output_file = await plan_trip_autonomous(tokyo_preferences)

    print(f"\n🎉 Your personalized trip plan is ready!")
    print(f"📖 Open '{output_file}' to view your complete itinerary.\n")


if __name__ == "__main__":
    """
    Run the autonomous trip planner example.

    This demonstrates the full autonomous pattern:
    - User provides complete preferences upfront
    - Agent works independently without questions
    - Agent produces deliverable (markdown file)
    - No user interaction required during execution
    """
    asyncio.run(main())
