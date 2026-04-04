from pydantic import BaseModel

class Issue(BaseModel):
    title: str
    body: str