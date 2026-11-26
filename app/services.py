from app import storage
from app.models import SampleRequest, SampleResponse


# def create_sample(request: SampleRequest) -> SampleResponse:
#     name = request.name.strip()
#     if not name:
#         raise ValueError("name must contain a non-space character")

#     item = SampleResponse(
#         id=storage.next_id,
#         name=name,
#         message=f"Hello, {name}!",
#     )
#     storage.items[item.id] = item
#     storage.next_id += 1
#     return item


def add_leave(request: SampleRequest) -> SampleResponse:
    emp_id=request.employeeId
    if not emp_id:
        raise ValueError("Unavailable employee id")
    item = SampleResponse(
        leaveId=storage.next_id,
        employeeId=emp_id,
        days=request.days+storage.employee_leaves[emp_id],
        status="PENDING",
    )
    
    storage.leaves[storage.next_id] = item
    storage.next_id += 1
    return item