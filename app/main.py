from fastapi import FastAPI
from app.routers.tickets import router as ticket_router 
app = FastAPI(title="Customer Ticket API")
app.include_router(ticket_router)
