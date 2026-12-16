from pydantic import BaseModel

class TicketCreate(BaseModel):
    customer : str
    issue : str
    priority: str = "low"

class TicketResponse(TicketCreate):
    id : int
    status : str