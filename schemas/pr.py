from pydantic import BaseModel

class PRCreate(BaseModel):
    title: str
    head: str
    base: str
    body: str | None = None