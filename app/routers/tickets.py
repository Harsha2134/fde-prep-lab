from fastapi import APIRouter, HTTPException
from app.schemas.ticket import TicketResponse,TicketCreate

from app.services.ticket_service import(
    create_ticket,
    list__tickets,
    get_ticket_by_id
)

router = APIRouter(prefix= "/tickets",tags=["tickets"])

@router.post("", status_code=201,response_model=TicketResponse)
def create_new_ticket(ticket_in:TicketCreate):
    return create_ticket(ticket_in)

@router.get("", response_model=list[TicketResponse])
def get_all_tickets(status: str | None = None):
    return list__tickets(status)


@router.get("/{tid}",response_model=TicketResponse)
def get_ticket(tid: int):
    ticket = get_ticket_by_id(tid)

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket id not found"
        )
    return ticket