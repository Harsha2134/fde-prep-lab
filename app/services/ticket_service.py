from app.schemas.ticket import TicketCreate,TicketResponse

tickets: list[TicketResponse] = []

def create_ticket(ticket_in: TicketCreate)-> TicketResponse:
    ticket =TicketResponse(
       id = len(tickets) + 1,
       status = "open",
       **ticket_in.model_dump()
    )

    tickets.append(ticket)
    return ticket

def  list_tickets(status:str | None = None) -> list[TicketResponse]:
   if status is None:
      return tickets
   
   return[ticket for ticket in tickets if ticket.status == status]


def get_ticket_by_id(tid: int)-> TicketResponse | None:
   for ticket in tickets:
      if ticket.id is tid:
         return ticket

   return None
    
