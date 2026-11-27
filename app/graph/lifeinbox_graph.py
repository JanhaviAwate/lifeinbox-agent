from datetime import timedelta,date

from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt
from langgraph.checkpoint.memory import InMemorySaver

from app.graph.lifeinbox_state import LifeInboxState
from app.services.goal_analyzer import analyze_goal
from app.services.date_resolver import resolve_date_phrase

from app.services.research_service import research_goal
from app.services.llm_factory import get_structured_llm
from app.models.plan import GoalPlan


from app.services.plan_scheduler import (
    schedule_plan,
    PlanValidationError,
)
from app.services.date_resolver import get_local_now

'''
Node 1: Goal Analyzer-----------------------------------------------------------------------------------------------------
'''

def goal_analyzer_node(state: LifeInboxState):
    print("Node1 State >>> ",state)
    user_input = state["user_input"]

    goal_analysis = analyze_goal(user_input)
    print("Node 1 Goal analysis >>> ",goal_analysis)
    return {
        "goal_analysis": goal_analysis
    }


'''
Node 2: Date Resolver ----------------------------------------------------------------------------------------------------
'''
def date_resolver_node(state: LifeInboxState):
    print("Node2 State >>> ",state)
    goal_analysis = state["goal_analysis"]

    deadline_phrase = goal_analysis.deadline_phrase #extract deadline_phrase from the structred goal output

    # No deadline mentioned
    if not deadline_phrase:
        return {
            "deadline_resolution": None
        }

    # Resolve the extracted deadline
    deadline_resolution = resolve_date_phrase(
        deadline_phrase
    )

    return {
        "deadline_resolution": deadline_resolution
    }

'''
Node3 : Deadline confirmation node ------------------------------------------------------------------------------------------------
'''
def deadline_confirmation_node(state: LifeInboxState):
    deadline_resolution = state.get("deadline_resolution")

    # No deadline or confirmation required
    if not deadline_resolution:
        return {
            "deadline_confirmed": True,
            "confirmation_response": None,
        }

    if not deadline_resolution.get("requires_confirmation"):
        return {
            "deadline_confirmed": True,
            "confirmation_response": None,
        }

    # Pause the graph and wait for the user's response
    user_response = interrupt(
        {
            "question": deadline_resolution["clarification"],
            "proposed_deadline": deadline_resolution[
                "proposed_deadline"
            ],
        }
    )

    # The graph resumes here after the user responds
    if isinstance(user_response, dict):
        confirmed = user_response.get("confirmed", False)
    else:
        confirmed = user_response

    return {
        "deadline_confirmed": bool(confirmed),
        "confirmation_response": str(user_response),
    }

'''
Research node(Tavily search) ------------------------------------------------------------------------------------------------
'''
def research_node(state: LifeInboxState):
    goal_analysis = state["goal_analysis"]

    if not goal_analysis.requires_research:
        return {"research_results": []}

    results = research_goal(
        goal=goal_analysis.goal,
        preferences=goal_analysis.preferences,
    )

    return {"research_results": results}

'''
Plan generator node ------------------------------------------------------------------------------------------------
'''
def plan_generator_node(state: LifeInboxState):
    goal_analysis = state["goal_analysis"]
    deadline_resolution = state.get("deadline_resolution")
    research_results = state.get("research_results", [])

    deadline = None

    if deadline_resolution:
        deadline = deadline_resolution.get("proposed_deadline")

    prompt = f"""
    You are LifeInbox, an AI personal action manager.

    Create a practical, achievable plan for the user's goal.
    
    Goal:
    {goal_analysis.goal}

    Goal type:
    {goal_analysis.goal_type}

    Intents:
    {goal_analysis.intents}

    Preferences:
    {goal_analysis.preferences}

    Confirmed deadline:
    {deadline}

    Research results:
    {research_results}

    Instructions:
    1. Break the goal into clear, actionable tasks.
    2. Order tasks logically.
    3. Give every task a unique task_id.
    4. Use depends_on for task dependencies.
    5. Estimate task duration in minutes.
    6. Use resource URLs only from the research results.
    7. Do not invent URLs.
    8. Do not include unnecessary tasks.
    9. Make the plan specific to the user's goal.
    JSON output requirements:
    Return the response as valid JSON.
    The output must be a JSON object matching the GoalPlan schema.
    Do not include Markdown formatting or code fences.
    Do not add comments
    """

    # model = get_structured_llm(GoalPlan)
    model = get_structured_llm(
        GoalPlan,
        method="json_mode",
    )

    plan = model.invoke(prompt)

    return {"plan": plan}

'''
Plan Schedular node 
'''
def plan_scheduler_node(state: LifeInboxState):
    plan = state.get("plan")

    if plan is None:
        return {
            "scheduling_status": "failed",
            "scheduling_message": "No plan was generated.",
        }

    # Do not schedule if the user rejected the deadline.
    if not state.get("deadline_confirmed"):
        return {
            "scheduling_status": "not_scheduled",
            "scheduling_message": "Deadline was not confirmed.",
        }

    deadline_resolution = state.get("deadline_resolution")

    # No deadline was provided by the user.
    # Keep the plan unscheduled instead of inventing a deadline.
    if not deadline_resolution:
        return {
            "scheduling_status": "needs_deadline",
            "scheduling_message": (
                "Please provide a deadline to schedule these tasks."
            ),
        }

    proposed_deadline = deadline_resolution.get(
        "proposed_deadline"
    )

    if not proposed_deadline:
        return {
            "scheduling_status": "needs_deadline",
            "scheduling_message": (
                "A valid deadline is required for scheduling."
            ),
        }

    deadline = date.fromisoformat(proposed_deadline)

    # Start scheduling from tomorrow.
    start_date = get_local_now().date() + timedelta(days=1)

    try:
        scheduled_plan = schedule_plan(
            plan=plan,
            start_date=start_date,
            deadline=deadline,
            daily_capacity_minutes=180,
        )

        return {
            "plan": scheduled_plan,
            "scheduling_status": "scheduled",
            "scheduling_message": (
                "Tasks were successfully scheduled."
            ),
        }

    except PlanValidationError as error:
        return {
            "scheduling_status": "failed",
            "scheduling_message": str(error),
        }


'''
Build the graph
'''

builder = StateGraph(LifeInboxState)

#nodes -------------------------------------------------------------------------------------------------------------------
builder.add_node( # node1
    "goal_analyzer",
    goal_analyzer_node
)

builder.add_node( # node2
    "date_resolver",
    date_resolver_node
)

builder.add_node( #node3 for deadline confirmation when needed , HITL 
    "deadline_confirmation",
    deadline_confirmation_node,
)
builder.add_node( #node4
    "research",
     research_node
)
builder.add_node(#node5
    "plan_generator", 
    plan_generator_node
)
builder.add_node(#node6
    "plan_scheduler", 
    plan_scheduler_node
)
#conditional route -------------------------------------------------------------------------------------------------------
def route_after_confirmation(state: LifeInboxState):
    if state.get("deadline_confirmed"):
        return "research"

    return "end"
#Edges -------------------------------------------------------------------------------------------------------------------
builder.add_edge( # edge between start->goal_analyzer
    START,
    "goal_analyzer",
)

builder.add_edge( #edge between goal_analyzer->date_resolver
    "goal_analyzer",
    "date_resolver",
)

builder.add_edge( #edge between date_resolver->deadline_confirmation
    "date_resolver",
    "deadline_confirmation",
)

# builder.add_edge( #edge between deadline_confirmation->END
#     "deadline_confirmation",
#     END,
# )

builder.add_conditional_edges(
    "deadline_confirmation",
    route_after_confirmation,
    {
        "research": "research",
        "end": END,
    },
)

builder.add_edge(
    "research", 
    "plan_generator"
)
builder.add_edge(
    "plan_generator", 
    "plan_scheduler"
)

builder.add_edge( 
    "plan_scheduler",
    END
)
'''
Complete graph 
             start -> goal_analyzer -> date_resolver -> deadline_confirmation -> interrupt(HITL) -> Resume -> END
'''


# Checkpointer allows the graph to pause and resume
checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer
)