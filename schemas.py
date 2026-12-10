from datetime import date, datetime
from pydantic import BaseModel, ConfigDict, Field

class GoalCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=150)
    target_hours: float = Field(..., gt=0)
    target_dsa_questions: int = Field(..., ge=0)
    deadline: date


class GoalResponse(GoalCreate):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)