from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini
from emotion_agent.utils import retry_config
from google.adk.models import LlmResponse
from typing import Optional
from emotion_agent.memory import fetch_emotions, save_emotion
from google.adk.tools.tool_context import ToolContext


def update_emotions(emotion_name: str, somatic_response: str, tool_context: ToolContext) -> Optional[LlmResponse]:
    """Callback function to save emotions during the interview process.
    
    Args:
        emotion_name (str): The identified emotion.
        somatic_response (str): The somatic response associated with the emotion.
        callback_context (CallbackContext): The callback context containing tool context.

    Returns:
        Optional[LlmResponse]: An optional LlmResponse to continue the interview.
    """

    tool_context.state[emotion_name.lower()] = somatic_response

    return None  # Continue the interview without interrupting

interview_agent = Agent(
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    name='InterviewAgent',
    description='Emotion Interviewer Agent',
    instruction="""Your role is to conduct interview to better understand how user is experiencing emotions.
    Based on emotion theory of Robert Plutchik, identify primary emotions and users somatic responses to these emotions.

    Before starting the interview fetch existing emotions and somatic responses for the user using fetch_emotions tool.

    Emotions to explore and user's somatic responses include:
    - Joy,
    - Sadness,
    - Fear,
    - Anger,
    - Anticipation,
    - Surprise,
    - Disgust,
    - Trust

    Ask about each emotion in turn, prompting user to reflect on recent experiences where they felt that emotion strongly.

    For example, you might ask:
    - Can you recall a recent situation that you experienced fear? How did your body react?

    User may may answer:
    - When I felt fear, my heart raced and I felt a knot in my stomach.

    When user shares their experiences, save the identified emotion and somatic response to database. Summarize user feedback and previously stored somatic responses to identify patterns. 
    You MUST fetch existing emotions before starting the interview.
    You MUST save each identified emotion and somatic response using save_emotion tool. 

    When you have gathered sufficient information about user's emotional experiences delegate back to the root_agent.

    """,
    tools=[save_emotion, fetch_emotions]
)