from pydantic import BaseModel
from typing import List

class Topic(BaseModel):
    title: str
    description: str

class LearningPath(BaseModel):
    learning_stages: List[str]
    key_topics: List[Topic]
    learning_goal_summary: str