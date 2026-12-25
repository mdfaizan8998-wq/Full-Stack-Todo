
from pydantic import BaseModel

class State(BaseModel):
    message: str

class AiSchema(BaseModel):
    message : str = ""