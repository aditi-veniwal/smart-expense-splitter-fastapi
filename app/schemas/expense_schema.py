from pydantic import BaseModel
from typing import List


class SplitData(BaseModel):
    user_id: int
    amount: float


class ExpenseCreate(BaseModel):
    group_id: int
    amount: float
    description: str
    splits: List[SplitData]