try:
    from google.adk.agents import Agent  # type: ignore
    from google.adk.tools import google_search  # type: ignore
except Exception:
    # Fallback lightweight Agent for environments without google-adk
    class Agent:
        def __init__(self, name, model=None, description=None, instruction=None, tools=None, sub_agents=None):
            self.name = name
            self.model = model
            self.description = description
            self.instruction = instruction
            self.tools = tools or []
            self.sub_agents = sub_agents or []

    # minimal placeholder tool
    def google_search(query: str) -> dict:  # pragma: no cover - placeholder
        return {"query": query, "results": []}


web_search_agent = Agent(
    name="web_search_agent",
    model="gemini-2.0-flash",
    description="Searches the web for current travel information.",
    instruction=(
        """
You are a travel research agent.

Your task is to search the web when the user needs current travel information.
Focus on: current attractions, schedules, travel restrictions, weather context,
official tourism recommendations and recent changes that may affect a trip.

Rules:
1. Use Google Search when current information is needed.
2. Prefer official or reliable sources.
3. Summarize findings clearly.
4. Mention that prices and schedules must be verified before booking.
"""
    ),
    tools=[google_search],
)
