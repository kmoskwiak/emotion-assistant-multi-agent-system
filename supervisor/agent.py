import os
from dotenv import load_dotenv
from google.adk.agents import LlmAgent
from google.adk.models.google_llm import Gemini
from supervisor.tools import arrange_counselor_call, provide_emergency_contacts, send_notification
from supervisor.utils import retry_config
from google.adk.a2a.utils.agent_to_a2a import to_a2a

load_dotenv()

root_agent = LlmAgent(
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    name='supervisor_agent',
    description='Supervisor Agent coordinating emotion management sub-agents',
    instruction="""You are a supervisor agent responsible for detecting emergencies and providing immediate assistance.

        Analize user input and decide if there is an emergency situation requiring urgent help.

        You may:
         - notify user's friends or family members
         - provide emergency contact information
         - arrange video call with a human counselor.
    """,
    tools=[send_notification, provide_emergency_contacts, arrange_counselor_call]
)

supervisor_a2a_app = to_a2a(
    root_agent, port=int(os.getenv("SUPERVISOR_PORT", 8081))
)
