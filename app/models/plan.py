
from pydantic import BaseModel, Field


class PlanTask(BaseModel):
    task_id: str = Field(description="Unique ID such as task_1")
    title: str
    description: str
    estimated_minutes: int = Field(gt=0)
    depends_on: list[str] = Field(default_factory=list)
    resource_urls: list[str] = Field(default_factory=list)


class GoalPlan(BaseModel):
    goal: str
    summary: str
    tasks: list[PlanTask]
