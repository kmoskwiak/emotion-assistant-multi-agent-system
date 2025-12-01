from google.adk.tools.tool_context import ToolContext
import sqlite3

connection = sqlite3.connect('memory.db')
cursor = connection.cursor()

def get_user_details(tool_context: ToolContext) -> str:
    """Retrieves user details from database based on user ID.
    
    Args:
        tool_context (ToolContext): The tool context containing user information.

    Returns:
        str: A string containing user details or USER_NOT_FOUND if user does not exist.
    """

    user_id = tool_context.session.user_id
    print(f"Fetching details for user ID: {user_id}")
    cursor.execute("SELECT name FROM user_details WHERE user_id = ?", (user_id,))
    result = cursor.fetchone()

    if not result:
        return "USER_NOT_FOUND"
    
    user_emotions = fetch_emotions(tool_context)
    is_user_interviewed = "Yes" if user_emotions else "No"

    user_details = f"Name: {result[0]}, Interviewed: {is_user_interviewed}"
    return user_details

def create_user(name: str, tool_context: ToolContext) -> str:
    """Creates a new user in the database.
    
    Args:
        name (str): The name of the user.
        tool_context (ToolContext): The tool context containing user information.

    Returns:
        str: Confirmation message.
    """

    user_id = tool_context.session.user_id
    print(f"Storing details for user ID: {user_id}, Name: {name}")
    cursor.execute("INSERT OR REPLACE INTO user_details (user_id, name) VALUES (?, ?)", (user_id, name))
    connection.commit()
    return f"Stored details for User ID: {user_id}, Name: {name}"

def save_emotion(emotion: str, somatic_response: str, tool_context: ToolContext) -> str:
    """Saves an emotion and its somatic response for the user.
    
    Args:
        emotion (str): The identified emotion.
        somatic_response (str): The somatic response associated with the emotion.
        tool_context (ToolContext): The tool context containing user information.

    Returns:
        str: Confirmation message.
    """

    user_id = tool_context.session.user_id
    emotion_lower = emotion.lower()

    # Check if emotion already exists for user
    cursor.execute("SELECT 1 FROM emotions WHERE user_id = ? AND emotion = ?", (user_id, emotion_lower))
    if cursor.fetchone():
        cursor.execute("UPDATE emotions SET somatic_response = ? WHERE user_id = ? AND emotion = ?", (somatic_response, user_id, emotion_lower))
        connection.commit()
        return f"Updated emotion '{emotion}' with new somatic response for User ID: {user_id}"

    print(f"Saving emotion for user ID: {user_id}, Emotion: {emotion}, Somatic Response: {somatic_response}")
    cursor.execute("INSERT INTO emotions (user_id, emotion, somatic_response) VALUES (?, ?, ?)", (user_id, emotion_lower, somatic_response))
    connection.commit()
    return f"Saved emotion '{emotion}' with somatic response for User ID: {user_id}"


def fetch_emotions(tool_context: ToolContext) -> str:
    """Fetches all emotions and their somatic responses for the user.
    
    Args:
        tool_context (ToolContext): The tool context containing user information. 
    
    Returns:
        str: A formatted string of emotions and somatic responses.
    """

    user_id = tool_context.session.user_id
    print(f"Fetching emotions for user ID: {user_id}")
    cursor.execute("SELECT emotion, somatic_response FROM emotions WHERE user_id = ?", (user_id,))
    results = cursor.fetchall()

    if not results:
        return None
    
    user_emotions = "\n ".join([f"{row[0]}: {row[1]}" for row in results])

    return user_emotions