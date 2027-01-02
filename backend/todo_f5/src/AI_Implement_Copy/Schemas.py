from typing import Any, Optional, TypedDict
from pydantic import BaseModel


class IState(TypedDict):
    message: str
    ai_reply: str
    action: Optional[str]
    task_data: Optional[dict[str, Any]]
    history: list[dict[str, str]]


class schema(BaseModel):
    message: str
    thread_id: str = "default"


class AIResponseSchema(BaseModel):
    message: str
    ai_response: str
    action: Optional[str] = None
    task: Optional[dict[str, Any]] = None
    thread_id: str = "default"
