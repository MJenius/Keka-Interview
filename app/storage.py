from app.models import SampleResponse

# Process-local storage: data resets when the server restarts.
items: dict[str, SampleResponse] = {}
next_id: int = 1

employee_leaves: dict[str,int] = {"emp-101": 0}  #emp_id:days
leaves: dict[int,SampleResponse] = {} # leaveId:   employeeId: str days: int status: str

