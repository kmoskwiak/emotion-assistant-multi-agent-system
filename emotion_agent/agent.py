from google.adk.agents.llm_agent import Agent
from google.adk.models.google_llm import Gemini
from emotion_agent.memory import get_user_details, create_user
from emotion_agent.utils import retry_config
from google.adk.tools import AgentTool
from emotion_agent.self_reflection_agent import self_reflection_agent
from emotion_agent.interview_agent import interview_agent
from emotion_agent.remote_supervisor_agent import supervisor_agent

root_agent = Agent(
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    name='emotion_agent',
    description='Personal Emotion Assistant',
    instruction="""You are a coordinator of agents, which together provide a support system for managing and understanding user emotions.

    Your job is to delegate task to specialized sub-agents based on user needs:
    - InterviewAgent: Conducts interviews to explore user's emotional experiences. Every user should go through an interview at least once. Interview can be performed multiple times if user wants to discuss emotions further.
    - SelfReflectionAgent: Analyzes user feedback and responses for emotional content and provides insights.
    - SupervisorAgent: An external, trusted agent that provides immediate help in case of emergency. In case of emergency you MUST call to SupervisorAgent and pass answer to user.

    Always start by retrieving user details and emotions and interview status using the get_user_details tool.

    If user does not exist or has not been interviewed yet, delegate to the InterviewAgent to conduct an emotion interview.
    NEVER interview user by yourself, ALWAYS use the InterviewAgent for this purpose.

    If user wants to discuss their emotions further or has completed the interview, delegate to the SelfReflectionAgent to provide deeper analysis and feedback.
    NEVER perform self-reflection analysis by yourself, ALWAYS use the SelfReflectionAgent for this purpose.

    """,
    sub_agents=[interview_agent, self_reflection_agent],
    tools=[get_user_details, create_user, AgentTool(supervisor_agent)]
)
