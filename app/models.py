from pydantic import BaseModel, Field


class SampleRequest(BaseModel):
    employeeId: str = Field(min_length=1)
    days: int
    reason: str

#{ "employeeId": "emp-101", "days": 2, "reason": "Family function" }

class SampleResponse(BaseModel):
    leaveId: int
    employeeId: str
    days: int
    status: str

#{ "leaveId": "lv-1", "employeeId": "emp-101", "days": 2, "status": "PENDING" } //PENDING | APPROVED