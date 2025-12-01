# Emotion Assistant

A multi-agent system designed to assist users in managing and understanding their emotions.

> [!CAUTION]
> Emotion Assistant is a learning project and not a substitute for professional mental health support.

## The problem

Many individuals struggle with identifying, understanding, and managing their emotions. Especially people with **ASD ([Autism Spectrum Disorder](https://en.wikipedia.org/wiki/Autism))** often find it challenging to recognize and articulate their feelings, leading to increased stress and difficulty in social interactions. Lack of *self-reflection* skill may lead to extreme somatic symptoms, *autistic meltdowns* or other emotional outbursts.

*Emotion awareness* - for some natural, for others is a skill to unlock. We can learn to recognize and label our emotions, by observing our body and behaviors. Some somatic reactions point to specific emotions, e.g., a racing heart may indicate anxiety or excitement, while a tight chest may signal stress or anger.

We can map emotions to somatic reactions and later use those relations to understand current emotional states. Devices like smartwatches may even help by providing real-time physiological data.

## Features

- guided and regular interviews to identify emotions and corresponding somatic reactions,
- self-reflection assistance, based on persistent memory of user's emotions and somatic reactions,
- insights from wearable devices (e.g., heart rate, sleep analysis, water intake, activity levels),
- integration with online Help Services via A2A protocol in case of emergency.

## Architecture

![Architecture Diagram](capstone.drawio.svg)

## Components

### emotion_agent (root_agent)

The main orchestrator agent that manages the overall emotional assistance process. It has access to memory service via MCP tools and can fetch user's details or create a new one.

It is responsible for delegating tasks to:

- Interview Agent - when user is has no emotions logged or want's to update them,
- Self-Reflection Agent - when user wants to reflect on their emotions based on interview data and wearable insights,

In case of emergency, it can escalate the situation to Supervisor Agent.

### Interview Agent

Conducts the interview and updates the memory with identified emotions and somatic reactions. It has access to past emotions via `fetch_emotions` tool and can save new emotions using `save_emotion` tool.

This agent is used in two ways:

- via delegation from root agent,
- as a tool invoked by Self-Reflection Agent.

![Interview](screens/interview.png)

#### memory service (emotion bank)

Currently it is a simple SQLite database. It is semi-persistent, as the data is lost when the container is destroyed. Emotions are stored per user. Each emotion has a name and somatic response description. Interview Agent is instructed to fetch existing emotions before starting the interview, and update them as needed. This allows to keep somatic responses up to date and keeps data usage efficient.

### Self-Reflection Agent (with emotion analysis and wearable insights)

Coordinates the self-reflection process. It performs a quick interview and invokes helper agents in parallel and sequential workflows.

EmotionMapAnalysisAgent and WearablesFeedbackAgent are invoked in parallel to analyze emotions and wearable data respectively. Their insights are then combined by SummaryEmotionFeedbackAgent to provide a comprehensive reflection summary to the user.

When needed, Self-Reflection Agent can invoke Interview Agent as a tool to update emotions.

![Self-Reflection](screens/self-reflect.png)

#### Wearables Feedback Agent

It has access to cloud services (mocked for now) to gather insights like heart rate, sleep quality, hydration levels, and activity data. It analyzes this data to provide feedback on how these factors may be influencing the user's emotional state.

#### Emotion Map Analysis Agent

Uses memory service to fetch user's emotions and somatic responses. It analyzes this data to identify correct emotion based on user's current somatic description.

### Session storage

Session data is stored in Sqlite database. Similar to memory service, it is semi-persistent and is lost when container is destroyed. Session storage is used to keep track of ongoing conversations and agent states.

### Supervisor Agent

Supervisor Agent was created to ensure user safety. Root Agent may call supervisor when it detects extreme emotional distress. To ensure unbiased decision making, Supervisor Agent is implemented as a separate service by third party, specialized company.

Integration via A2A protocol allows user to choose supervisor provider.

![Supervisor](screens/supervisor.png)

# Local development

1. Clone the repository
2. Set up a virtual environment and install dependencies

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. Set up environment variables for Google GenAI and other services

   ```bash
   cp .env.example .env
   # Edit .env file to add your credentials
   ```

4. Initialize the database

   ```bash
   python create_memory_db.py
   ```

5. Run the application

   ```bash
   python main.py
   # and in another terminal
   python supervisor_main.py
   ```

6. Go to `http://localhost:8080` to interact with the Emotion Assistant. You will be redirect to URL similar to:

```
http://localhost:8080/dev-ui/?app=emotion_agent&session=d911f974-aecc-48ef-956d-e235b0d79adf&userId=user
```

where `session` is a unique session ID and `userId` is the user identifier. If you want to test with different user, change `userId` parameter. For example:

```
http://localhost:8080/dev-ui/?app=emotion_agent&session=some-session-id&userId=testuser
```

## Deployment

Agents are prepared to be deployed on Kubernetes using Helm charts located in the `helm/` directory.

### Build and publish docker images

```bash
# Build Emotion Agent image
docker build -t your-dockerhub-username/emotion-agent:latest -f Dockerfile .
docker push your-dockerhub-username/emotion-agent:latest

# Build Supervisor Agent image
docker build -t your-dockerhub-username/supervisor-agent:latest -f Dockerfile.supervisor .
docker push your-dockerhub-username/supervisor-agent:latest
```

### Install Helm charts

```bash
helm upgrade emotion-agent ./helm/emotion_agent \ 
   --install \ 
   --namespace agents \ 
   --create-namespace \
   --set IMAGE="your-dockerhub-username/emotion-agent:latest"
   --set GOOGLE_API_KEY="your-google-api-key" \
   --set SUPERVISOR_AGENT_URL="http://supervisor-agent.agents.svc.cluster.local" \
   --set SUPERVISOR_PORT="8080"

helm upgrade supervisor-agent ./helm/supervisor_agent \
   --install \ 
   --namespace agents \ 
   --create-namespace \
   --set IMAGE="your-dockerhub-username/supervisor-agent:latest" \
   --set GOOGLE_API_KEY="your-google-api-key" \
```

### Final notes

This is project was created to explore Google ADK and multi-agents systems covered in [5-Day AI Agents Intensive Course with Google](https://www.kaggle.com/learn-guide/5-day-agents).
