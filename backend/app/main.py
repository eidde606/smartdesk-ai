from fastapi import FastAPI, status

from schemas.ticket_schema import TicketCreate
from .api.ticket_routes import router as ticket_router
app = FastAPI()


@app.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    return {"status": "healthy"}



app.include_router(ticket_router, prefix="/api")