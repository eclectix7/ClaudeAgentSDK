"""
Trip Planning Examples with Custom Tools

This module demonstrates using custom tools (weather and task management)
directly with the trip planning agent. It shows practical examples of:
1. Fetching weather forecasts for travel destinations
2. Creating and managing trip planning tasks
3. Combining both tools for comprehensive trip planning
"""

import asyncio
from tools.weather_tool import get_weather, get_weather_summary
from tools.task_manager import TaskManager


# Common travel destination coordinates
DESTINATIONS = {
    'Paris': {'lat': 48.8566, 'lon': 2.3522},
    'London': {'lat': 51.5074, 'lon': -0.1278},
    'Tokyo': {'lat': 35.6762, 'lon': 139.6503},
    'New York': {'lat': 40.7128, 'lon': -74.0060},
    'Rome': {'lat': 41.9028, 'lon': 12.4964},
}


async def example_1_weather_check():
    """
    Example 1: Check weather for a single destination.

    This demonstrates basic weather tool usage for trip planning.
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Weather Check for Paris")
    print("=" * 70 + "\n")

    # Get weather for Paris
    paris = DESTINATIONS['Paris']
    summary = await get_weather_summary(
        paris['lat'],
        paris['lon'],
        location_name="Paris, France"
    )

    print(summary)
    print("\n" + "-" * 70)


async def example_2_multi_city_weather():
    """
    Example 2: Compare weather across multiple destinations.

    This helps users decide between different travel destinations
    based on current weather conditions.
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Multi-City Weather Comparison")
    print("=" * 70 + "\n")

    cities_to_check = ['Paris', 'London', 'Rome']

    print("Fetching weather for multiple destinations...\n")

    for city in cities_to_check:
        coords = DESTINATIONS[city]
        summary = await get_weather_summary(
            coords['lat'],
            coords['lon'],
            location_name=city
        )
        print(summary)
        print()

    print("-" * 70)


async def example_3_task_management():
    """
    Example 3: Create and manage trip planning tasks.

    This demonstrates the task manager for organizing trip activities.
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Trip Planning Task Management")
    print("=" * 70 + "\n")

    # Initialize task manager
    task_manager = TaskManager()
    await task_manager.initialize_database()

    print("Creating trip planning tasks...\n")

    # Create sample tasks
    task1_id = await task_manager.create_task(
        title="Book flight to Paris",
        description="Search for flights in early June",
        priority="high",
        due_date="2025-05-15"
    )

    task2_id = await task_manager.create_task(
        title="Research Paris hotels",
        description="Find hotels near the Eiffel Tower",
        priority="high"
    )

    task3_id = await task_manager.create_task(
        title="Create Paris itinerary",
        description="Plan daily activities and restaurant reservations",
        priority="medium"
    )

    task4_id = await task_manager.create_task(
        title="Check passport validity",
        description="Ensure passport is valid for 6 months",
        priority="high",
        due_date="2025-04-01"
    )

    # List all tasks
    print("\nAll trip planning tasks:")
    tasks = await task_manager.list_tasks()
    for task in tasks:
        print(f"  #{task['id']}: {task['title']} [{task['priority']}] - {task['status']}")

    # Update a task status
    print(f"\nMarking task #{task4_id} as in progress...")
    await task_manager.update_task(task4_id, status='in_progress')

    # Complete a task
    print(f"Completing task #{task1_id}...")
    await task_manager.mark_complete(task1_id)

    # Get task counts
    counts = await task_manager.get_task_count()
    print(f"\nTask Summary:")
    print(f"  Total: {counts['total']}")
    print(f"  Pending: {counts['pending']}")
    print(f"  In Progress: {counts['in_progress']}")
    print(f"  Completed: {counts['completed']}")

    print("\n" + "-" * 70)


async def example_4_combined_workflow():
    """
    Example 4: Complete trip planning workflow combining both tools.

    This demonstrates a realistic workflow using both weather and task
    management tools together for comprehensive trip planning.
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 4: Complete Trip Planning Workflow")
    print("=" * 70 + "\n")

    # Step 1: Check weather for destination
    print("Step 1: Checking weather for Paris...")
    paris = DESTINATIONS['Paris']
    weather = await get_weather(paris['lat'], paris['lon'])

    current = weather['current_weather']
    print(f"Current temperature: {current['temperature']}°C")
    print(f"Wind speed: {current['wind_speed']} m/s\n")

    # Step 2: Create tasks based on weather
    task_manager = TaskManager()
    await task_manager.initialize_database()

    print("Step 2: Creating weather-appropriate tasks...")

    # Check if it's cold (below 15°C) and create appropriate tasks
    if current['temperature'] < 15:
        await task_manager.create_task(
            title="Pack warm clothing",
            description=f"Temperature is {current['temperature']}°C - pack jacket and layers",
            priority="medium"
        )
    else:
        await task_manager.create_task(
            title="Pack light clothing",
            description=f"Temperature is {current['temperature']}°C - pack summer clothes",
            priority="medium"
        )

    # Check wind conditions
    if current['wind_speed'] > 10:
        await task_manager.create_task(
            title="Check outdoor activity feasibility",
            description=f"High winds ({current['wind_speed']} m/s) - review outdoor plans",
            priority="low"
        )

    # Step 3: Create standard planning tasks
    print("\nStep 3: Creating standard trip planning tasks...")

    await task_manager.create_task(
        title="Book Louvre Museum tickets",
        description="Reserve timed entry tickets online",
        priority="high"
    )

    await task_manager.create_task(
        title="Make dinner reservations",
        description="Book restaurants for key evenings",
        priority="medium"
    )

    # Step 4: Review all tasks
    print("\nStep 4: Reviewing all trip tasks...")
    tasks = await task_manager.list_tasks()

    print(f"\nCreated {len(tasks)} tasks for Paris trip:")
    for task in tasks:
        due = f" (Due: {task['due_date']})" if task['due_date'] else ""
        print(f"  [{task['priority'].upper()}] {task['title']}{due}")

    print("\n" + "-" * 70)
    print("Trip planning workflow complete!")
    print("-" * 70)


async def run_all_examples():
    """
    Run all custom tool examples sequentially.
    """
    print("\n" + "=" * 70)
    print(" CUSTOM TOOLS DEMONSTRATION - Weather & Task Management")
    print("=" * 70)
    print("\nThese examples demonstrate using custom tools for trip planning:")
    print("  1. Weather forecasts from yr.no API")
    print("  2. SQLite-based task management")
    print("  3. Combined workflow using both tools")
    print("=" * 70)

    # Run each example
    await example_1_weather_check()
    await asyncio.sleep(1)

    await example_2_multi_city_weather()
    await asyncio.sleep(1)

    await example_3_task_management()
    await asyncio.sleep(1)

    await example_4_combined_workflow()

    print("\n" + "=" * 70)
    print(" All examples completed successfully!")
    print("=" * 70 + "\n")


async def run_single_example(example_number: int):
    """
    Run a single example by number (useful for testing).

    Args:
        example_number: Example number (1-4)
    """
    examples = {
        1: example_1_weather_check,
        2: example_2_multi_city_weather,
        3: example_3_task_management,
        4: example_4_combined_workflow,
    }

    if example_number in examples:
        await examples[example_number]()
    else:
        print(f"Invalid example number. Choose between 1 and 4")


if __name__ == "__main__":
    # Run all examples (default)
    asyncio.run(run_all_examples())

    # Or run a single example (uncomment for testing)
    # asyncio.run(run_single_example(1))
