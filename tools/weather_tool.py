"""
Weather Tool for Trip Planning Agent

This module integrates with the yr.no weather API to fetch weather forecasts
for trip planning destinations. The yr.no API is provided by the Norwegian
Meteorological Institute and requires proper User-Agent identification.

API Documentation: https://developer.yr.no/doc/GettingStarted/
"""

import aiohttp
from typing import Dict, Tuple, Optional
from datetime import datetime


# Yr.no API endpoint for location forecasts
YR_NO_API_URL = "https://api.met.no/weatherapi/locationforecast/2.0/compact"

# Required User-Agent header per yr.no API terms of service
USER_AGENT = "ClaudeTripPlanner/1.0 (github.com/anthropics/claude-agent-sdk)"


def validate_coordinates(lat: float, lon: float) -> Tuple[float, float]:
    """
    Validate and truncate coordinates to 4 decimal places.

    Per yr.no API requirements, coordinates should not have more than
    4 decimal places for optimal performance and caching.

    Args:
        lat: Latitude coordinate
        lon: Longitude coordinate

    Returns:
        Tuple of (latitude, longitude) truncated to 4 decimals

    Raises:
        ValueError: If coordinates are out of valid range
    """
    # Validate latitude range
    if not -90 <= lat <= 90:
        raise ValueError(f"Latitude must be between -90 and 90, got {lat}")

    # Validate longitude range
    if not -180 <= lon <= 180:
        raise ValueError(f"Longitude must be between -180 and 180, got {lon}")

    # Truncate to 4 decimal places
    lat_truncated = round(lat, 4)
    lon_truncated = round(lon, 4)

    return lat_truncated, lon_truncated


async def get_weather(latitude: float, longitude: float) -> Dict:
    """
    Fetch weather forecast for given coordinates from yr.no API.

    This function queries the yr.no Locationforecast 2.0 API for weather
    data at the specified coordinates. The API returns weather forecasts
    including temperature, precipitation, wind, and other meteorological data.

    Args:
        latitude: Latitude coordinate (will be truncated to 4 decimals)
        longitude: Longitude coordinate (will be truncated to 4 decimals)

    Returns:
        Dict containing weather forecast data with the following structure:
        {
            'location': {'lat': float, 'lon': float},
            'current_weather': {
                'temperature': float,
                'summary': str,
                'timestamp': str
            },
            'forecast': [
                {
                    'time': str,
                    'temperature': float,
                    'precipitation': float,
                    'wind_speed': float
                },
                ...
            ]
        }

    Raises:
        ValueError: If coordinates are invalid
        aiohttp.ClientError: If API request fails
        Exception: For other errors during API call
    """
    try:
        # Validate and truncate coordinates
        lat, lon = validate_coordinates(latitude, longitude)

        # Prepare request headers
        headers = {
            'User-Agent': USER_AGENT
        }

        # Prepare query parameters
        params = {
            'lat': lat,
            'lon': lon
        }

        # Make API request
        async with aiohttp.ClientSession() as session:
            async with session.get(
                YR_NO_API_URL,
                headers=headers,
                params=params
            ) as response:
                # Check for errors
                if response.status == 403:
                    raise Exception(
                        "403 Forbidden - Invalid User-Agent header. "
                        "Please ensure proper identification is provided."
                    )
                elif response.status == 422:
                    raise Exception(
                        f"422 Unprocessable Entity - Location ({lat}, {lon}) "
                        "is not covered by this weather service."
                    )
                elif response.status != 200:
                    raise Exception(
                        f"Weather API returned status {response.status}: "
                        f"{await response.text()}"
                    )

                # Parse JSON response
                data = await response.json()

                # Extract and format weather data
                weather_data = _format_weather_data(data, lat, lon)

                return weather_data

    except ValueError as error:
        print(f"Error: Invalid coordinates - {error}")
        raise
    except aiohttp.ClientError as error:
        print(f"Error: Failed to fetch weather data - {error}")
        raise
    except Exception as error:
        print(f"Error: Unexpected error while fetching weather - {error}")
        raise


def _format_weather_data(api_response: Dict, lat: float, lon: float) -> Dict:
    """
    Format raw yr.no API response into simplified structure.

    Args:
        api_response: Raw JSON response from yr.no API
        lat: Latitude coordinate
        lon: Longitude coordinate

    Returns:
        Formatted weather data dictionary
    """
    properties = api_response.get('properties', {})
    timeseries = properties.get('timeseries', [])

    # Get current weather (first time entry)
    current = None
    if timeseries:
        first_entry = timeseries[0]
        instant_data = first_entry.get('data', {}).get('instant', {}).get('details', {})
        current = {
            'temperature': instant_data.get('air_temperature'),
            'humidity': instant_data.get('relative_humidity'),
            'wind_speed': instant_data.get('wind_speed'),
            'timestamp': first_entry.get('time')
        }

    # Get forecast for next 24 hours (hourly data)
    forecast = []
    for entry in timeseries[:24]:  # First 24 hours
        instant_data = entry.get('data', {}).get('instant', {}).get('details', {})
        next_1h = entry.get('data', {}).get('next_1_hours', {})

        forecast_entry = {
            'time': entry.get('time'),
            'temperature': instant_data.get('air_temperature'),
            'precipitation': next_1h.get('details', {}).get('precipitation_amount', 0),
            'wind_speed': instant_data.get('wind_speed'),
            'symbol_code': next_1h.get('summary', {}).get('symbol_code', 'unknown')
        }
        forecast.append(forecast_entry)

    # Combine into final structure
    weather_data = {
        'location': {
            'lat': lat,
            'lon': lon
        },
        'current_weather': current,
        'forecast': forecast,
        'updated_at': properties.get('meta', {}).get('updated_at')
    }

    return weather_data


async def get_weather_summary(latitude: float, longitude: float,
                              location_name: Optional[str] = None) -> str:
    """
    Get a human-readable weather summary for a location.

    This is a convenience function that fetches weather data and formats
    it into a readable text summary suitable for display to users.

    Args:
        latitude: Latitude coordinate
        longitude: Longitude coordinate
        location_name: Optional human-readable location name

    Returns:
        Formatted weather summary string
    """
    try:
        weather = await get_weather(latitude, longitude)

        # Extract current weather
        current = weather.get('current_weather', {})
        temp = current.get('temperature')
        humidity = current.get('humidity')
        wind_speed = current.get('wind_speed')

        # Build summary
        location = location_name or f"({latitude}, {longitude})"
        summary_parts = [f"Weather for {location}:"]

        if temp is not None:
            summary_parts.append(f"Temperature: {temp}°C")
        if humidity is not None:
            summary_parts.append(f"Humidity: {humidity}%")
        if wind_speed is not None:
            summary_parts.append(f"Wind Speed: {wind_speed} m/s")

        # Add forecast summary
        forecast = weather.get('forecast', [])
        if forecast:
            summary_parts.append(f"\n24-hour forecast: {len(forecast)} hourly entries available")

        return "\n".join(summary_parts)

    except Exception as error:
        return f"Unable to fetch weather for {location_name or 'location'}: {error}"
