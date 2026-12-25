from typing import TypedDict
from pydantic import BaseModel



class IState(TypedDict):
    message: str
    ai_reply: str


class schema(BaseModel):
    message: str
    
