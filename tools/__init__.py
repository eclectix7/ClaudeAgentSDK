"""
Trip Planning Agent Custom Tools

This package provides custom tools for the trip planning agent:
- weather_tool: Weather forecasts from yr.no API
- task_manager: SQLite-based task management
"""

from .weather_tool import (
    get_weather,
    get_weather_summary,
    validate_coordinates
)

from .task_manager import (
    TaskManager,
    TASK_STATUS,
    TASK_PRIORITY
)

__all__ = [
    # Weather tool functions
    'get_weather',
    'get_weather_summary',
    'validate_coordinates',

    # Task manager
    'TaskManager',
    'TASK_STATUS',
    'TASK_PRIORITY',
]
