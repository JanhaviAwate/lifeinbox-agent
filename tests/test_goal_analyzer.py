
from app.services.goal_analyzer import analyze_goal


def test_analyze_learning_goal():
    result = analyze_goal(
        "I want to complete AWS Fundamentals by this weekend. "
        "Suggest a breakdown of topics."
    )

    assert "AWS Fundamentals" in result.goal
    assert result.goal_type == "learning"
    assert "create_plan" in result.intents
    assert result.deadline_phrase is not None
    assert "weekend" in result.deadline_phrase.lower()
    assert result.requires_research is True
