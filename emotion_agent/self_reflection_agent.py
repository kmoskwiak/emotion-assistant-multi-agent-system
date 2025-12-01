from emotion_agent.interview_agent import interview_agent
from emotion_agent.memory import fetch_emotions
from emotion_agent.utils import retry_config
from google.adk.agents import Agent, ParallelAgent, SequentialAgent
from google.adk.tools import AgentTool
from google.adk.models.google_llm import Gemini
from wearables.get_wearables_data_tool import get_wearables_data_tool

emotion_analysis_agent = Agent(
    name="EmotionMapAnalysisAgent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    instruction="""Based on the collected emotions and somatic responses from the user, 
    analyze the data to identify patterns and insights about the user's emotional experiences.
    Provide a summary of your analysis highlighting key emotional themes and somatic responses.
    """,
    output_key="user_emotion_map_analysis",
    tools=[fetch_emotions]
)

wearables_feedback_agent = Agent(
    name="WearablesFeedbackAgent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    instruction="""You have access to user wearables like smartwatch.
    Analyze the wearables data to provide insights into user's emotional states and physical responses.
    Provide analysis if there are correlations between somatic descriptions and wearables data.
    Summarize your findings in a concise report.
    """,
    output_key="wearables_feedback_summary",
    tools=[get_wearables_data_tool],
)

summary_emotion_feedback_agent = Agent(
    name="SummaryEmotionFeedbackAgent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    instruction="""Using the analyses from the EmotionMapAnalysisAgent and WearablesFeedbackAgent,
    synthesize a comprehensive summary of insights regarding the user's emotional well-being.
    Provide actionable suggestions for the user to better understand and manage their emotions based on.

    """,
    output_key="comprehensive_emotion_feedback",
)

parallel_emotion_feedback_agent = ParallelAgent(
    name="ParallelEmotionFeedbackAgent",
    sub_agents=[emotion_analysis_agent, wearables_feedback_agent],
)

sequential_emotion_feedback_agent = SequentialAgent(
    name="SequentialEmotionFeedbackAgent",
    description="Agent that has access to users data to perform emotional feedback analysis.",
    sub_agents=[parallel_emotion_feedback_agent, summary_emotion_feedback_agent],
)

"""
Self-reflection agent 
"""
self_reflection_agent = Agent(
    name="SelfReflectionCoordinatorAgent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    instruction="""You help user to reflect on their emotional experiences.
    Ask user about current somatic sensations. After gathering user input on somatic sensations,
    use the SequentialEmotionFeedbackAgent to analyze and provide feedback based on user's emotional data and wearables data.
    Provide user with summarized insights and suggestions for emotional well-being.

    After providing feedback ask user for confirmation. If user confirms that feedback call InterviewAgent with list of emotions and somatic responses to update database.
    """,
    tools=[AgentTool(sequential_emotion_feedback_agent), AgentTool(interview_agent)],
)