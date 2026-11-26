
from langgraph.types import Command

from app.graph.lifeinbox_graph import graph


def test_lifeinbox_graph():

    config = {
        "configurable": {
            "thread_id": "lifeinbox-test-1"
        }
    }

    # First invocation: graph pauses at interrupt
    result = graph.invoke(
        {
            "user_input": (
                "I want to prepare for my AI interview "
                "in the next 7 days."
            )
        },
        config=config,
    )

    print("\nGraph paused:")
    print(result)

    # Check that the graph is waiting for confirmation
    assert "__interrupt__" in result

    # Resume after user confirms
    resumed_result = graph.invoke(
        Command(
            resume={
                "confirmed": True
            }
        ),
        config=config,
    )

    print("\nGraph resumed:")
    print(resumed_result)

    assert resumed_result["deadline_confirmed"] is True

    print("\nFinal Goal Analysis:")
    print(resumed_result["goal_analysis"])

    print("\nResearch Results:")
    for result in resumed_result.get("research_results", []):
        print(result["title"])
        print(result["url"])

    print("\nGenerated Plan:")
    plan = resumed_result["plan"]

    print(plan.model_dump_json(indent=2))

