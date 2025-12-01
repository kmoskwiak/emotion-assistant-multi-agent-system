import os
from google.adk.agents.remote_a2a_agent import (
    RemoteA2aAgent,
    AGENT_CARD_WELL_KNOWN_PATH,
)

supervisor_agent = RemoteA2aAgent(
    name="supervisor_agent",
    description="""This is external, trusted supervisor agent. It provides user immediate help in case of emergency.
    """,
    agent_card=f"{os.getenv('SUPERVISOR_AGENT_URL')}:{os.getenv('SUPERVISOR_PORT')}{AGENT_CARD_WELL_KNOWN_PATH}",
)