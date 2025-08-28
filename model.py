from pydantic import BaseModel


class SortedObject(BaseModel):
    width: int
    height: int
    length: int
    weight: int