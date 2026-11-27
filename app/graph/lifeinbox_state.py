from typing import TypedDict
from app.models.plan import GoalPlan
from app.models.goal import GoalAnalysis
'''
Langgraph passes this state between nodes for eg. after goal analyzer runs , 
the state will contain the value in goal_analysis with the structured output received from llm , also the user_input
When the date_resolver runs the value will be filled in for deadline_resolution

'''

class LifeInboxState(TypedDict, total=False):
    user_input: str
    goal_analysis: GoalAnalysis
    deadline_resolution: dict | None
    deadline_confirmed: bool | None
    confirmation_response: str | None
    research_results: list[dict]
    plan: GoalPlan
    scheduling_status: str
    scheduling_message: str | None
