
from datetime import date
from typing import Any

from pydantic import BaseModel, Field, model_validator


class PlanTask(BaseModel):
    task_id: str
    title: str
    description: str
    estimated_minutes: int = Field(gt=0)
    depends_on: list[str] = Field(default_factory=list)
    resource_urls: list[str] = Field(default_factory=list)

    scheduled_start: date | None = None
    scheduled_end: date | None = None

    @model_validator(mode="before")
    @classmethod
    def normalize_task_fields(cls, data: Any):
        if not isinstance(data, dict):
            return data

        data = data.copy()

        # Accept duration_minutes as an alternative.
        if "estimated_minutes" not in data:
            data["estimated_minutes"] = data.get(
                "duration_minutes"
            )

        # Accept resources as an alternative.
        if "resource_urls" not in data:
            data["resource_urls"] = data.get(
                "resources", []
            )

        # Generate a title if the model omitted one.
        if not data.get("title"):
            description = data.get("description", "")
            data["title"] = description[:70].strip()

        return data


class GoalPlan(BaseModel):
    goal: str
    summary: str = ""
    tasks: list[PlanTask]
    deadline: date | None = None

    @model_validator(mode="before")
    @classmethod
    def normalize_plan_fields(cls, data: Any):
        if not isinstance(data, dict):
            return data

        data = data.copy()

        # Provide a summary if the model omitted it.
        if not data.get("summary"):
            goal = data.get("goal", "your goal")
            data["summary"] = f"Plan to achieve: {goal}"

        return data
