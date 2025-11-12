# Claude Agent SDK

## User Query

We are building an Agent using the Claude Agent SDK in Python. We will do this in several steps, starting with a basic agent that responds to simple trip planning queries.

We will add memory, and tools in future steps, so for now let us just start by using the query approach for stateless interactions. No memory at this stage.

Please add some travel-related examples in the code to demonstrate how this works. Lets say we are planning a trip to Paris.

## Prompt 2

Let us expand our agent functionality and add conversational trip planning with memory.

Create some examples in the code relating to a multi-turn conversational trip planning for illustration purposes.

Now we want to change away from the query approach.

## Prompt 3

Now let us expand our agent with some trip planning tools!

1. Let us create one weather tool that uses the yr.no API - docs are here: https://developer.yr.no/doc/GettingStarted/
2. Let us create a task management tool that uses an SQLite database to create and manage planning tasks for our trips

## Prompt 4

Lets take our agent to the next level now that we have tools in tool_demo_agent.py. Now let us make a fully autonomous trip planning agents that work toward goals independently, without asking for questions. The users feeds in preferences, and the agent works through with the tools available until goal is achieved.

The user needs to input enough information at step one in the example. Ultrathink this through before you implement the agent.

## UI Prompt

Create a production-ready web interface for the trip planning assistant using Gradio. It should be elegant, simple yet intuitive to use. We should both be able to ask simple trip planning related questions, and ask for a complete plan.