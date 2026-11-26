'''
To extract user's goal and intent
Schema :
    goal,
    goal_type,
    intents,
    deadline_phrase,
    preferences,
    requires_research

GoalAnalysis is the structured goal output with above schema 

'''
# from langchain_openai import ChatOpenAI
# from langchain_google_genai import ChatGoogleGenerativeAI
from app.models.goal import GoalAnalysis
from app.services.llm_factory import get_structured_llm
from dotenv import load_dotenv

load_dotenv()

def get_goal_analyzer():
    return get_structured_llm(GoalAnalysis)


def analyze_goal(user_input: str) -> GoalAnalysis:
    analyzer = get_goal_analyzer()

    result = analyzer.invoke(
        [
            (
                "system",
                """
                You are the Goal Analyzer for LifeInbox.

                Extract the user's goal and intended actions.

                Rules:
                - Do not create a plan yet.
                - Do not calculate dates.
                - Preserve the user's actual constraints.
                - Use multiple intents when appropriate.
                - Set requires_research to true when current or
                  external information would improve the answer.
                - Do not invent a deadline if none was provided.
                """,
            ),
            ("human", user_input),
        ]
    )

    return result
