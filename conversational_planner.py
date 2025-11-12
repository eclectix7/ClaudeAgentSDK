"""
Conversational Trip Planning Agent using Claude Agent SDK

This module provides a stateful conversational trip planning agent that
maintains memory and context across multiple turns using ClaudeSDKClient.

Unlike the stateless query() approach, this implementation allows for
natural multi-turn conversations where the agent remembers previous
exchanges and can build upon them.
"""

from claude_agent_sdk import ClaudeSDKClient, ClaudeAgentOptions
import asyncio
from typing import List, Dict


class ConversationalTripPlanner:
    """
    A stateful trip planning agent that maintains conversation history
    and context across multiple user interactions.

    This class uses ClaudeSDKClient to enable memory and context retention,
    allowing for natural conversational flows in trip planning scenarios.
    """

    def __init__(self, cwd: str = "/home/aeneas/Dev/ai-dev/ClaudeAgentSDK"):
        """
        Initialize the conversational trip planner.

        Args:
            cwd: Working directory for the agent
        """
        self.cwd = cwd
        self.client = None
        self.conversation_history: List[Dict[str, str]] = []

    async def start_session(self):
        """
        Start a new conversational session with the agent.

        This initializes the ClaudeSDKClient with appropriate options
        for trip planning conversations.
        """
        # Configure agent options for conversational interactions
        options = ClaudeAgentOptions(
            # Allow Read tool for accessing reference materials
            allowed_tools=["Read"],
            # Auto-accept edits to avoid prompts during execution
            permission_mode='acceptEdits',
            # Set working directory
            cwd=self.cwd
        )

        # Initialize the client for stateful conversations
        self.client = ClaudeSDKClient(options=options)
        print("✓ Conversation session started")

    async def send_message(self, user_message: str) -> str:
        """
        Send a message to the agent and get the response.

        The agent maintains memory of all previous messages in this session,
        allowing it to reference earlier parts of the conversation.

        Args:
            user_message: The user's message/query

        Returns:
            The agent's complete response
        """
        if not self.client:
            raise RuntimeError("Session not started. Call start_session() first.")

        # Store user message in conversation history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        print(f"\n{'='*70}")
        print(f"User: {user_message}")
        print(f"{'='*70}\n")

        # Send message and collect response
        response_text = ""

        try:
            # Use send_message for conversational interactions
            # The client maintains context across all messages in the session
            async for message in self.client.send_message(user_message):
                print(message, end='', flush=True)
                response_text += message

            print(f"\n{'-'*70}\n")

            # Store agent response in conversation history
            self.conversation_history.append({
                "role": "assistant",
                "content": response_text
            })

            return response_text

        except Exception as error:
            print(f"\nError occurred while processing message: {error}")
            raise

    async def end_session(self):
        """
        End the current conversation session.

        This closes the client connection and clears the conversation history.
        """
        if self.client:
            # Close the client connection
            await self.client.close()
            self.client = None
            print("✓ Conversation session ended")

    def get_conversation_history(self) -> List[Dict[str, str]]:
        """
        Get the complete conversation history for this session.

        Returns:
            List of message dictionaries with 'role' and 'content' keys
        """
        return self.conversation_history

    def display_conversation_summary(self):
        """
        Display a summary of the conversation showing all exchanges.
        """
        print("\n" + "="*70)
        print(" CONVERSATION SUMMARY")
        print("="*70)

        for idx, message in enumerate(self.conversation_history, 1):
            role = message['role'].upper()
            content = message['content'][:100] + "..." if len(message['content']) > 100 else message['content']
            print(f"\n{idx}. {role}: {content}")

        print("\n" + "="*70)
        print(f"Total exchanges: {len(self.conversation_history) // 2}")
        print("="*70 + "\n")


async def simple_conversation_example():
    """
    Demonstrate a simple multi-turn conversation with memory.

    This example shows how the agent remembers previous messages
    and can reference them in follow-up responses.
    """
    print("\n" + "="*70)
    print(" SIMPLE CONVERSATIONAL EXAMPLE - Multi-Turn with Memory")
    print("="*70)
    print("\nThis demonstrates how the agent maintains context across")
    print("multiple turns in a conversation.")
    print("="*70 + "\n")

    # Create and start the conversational agent
    planner = ConversationalTripPlanner()
    await planner.start_session()

    try:
        # Turn 1: Initial inquiry about Paris
        await planner.send_message(
            "I'm planning a trip to Paris. What are the must-see attractions?"
        )

        await asyncio.sleep(1)

        # Turn 2: Follow-up question (agent should remember we're discussing Paris)
        await planner.send_message(
            "Which of those attractions would you recommend for a 3-day visit?"
        )

        await asyncio.sleep(1)

        # Turn 3: Another follow-up (testing memory retention)
        await planner.send_message(
            "What's the best way to get between these locations?"
        )

        # Display conversation summary
        planner.display_conversation_summary()

    finally:
        # Always close the session
        await planner.end_session()


async def main():
    """
    Main function demonstrating conversational trip planning.
    """
    await simple_conversation_example()


if __name__ == "__main__":
    # Run the conversational example
    asyncio.run(main())
