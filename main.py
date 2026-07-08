from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models
from database import engine, get_db
from schema import ShipmentUpdate
from services import update_shipment_service

app = FastAPI()


models.Base.metadata.create_all(bind=engine)

@app.put("/shipments/{shipment_id}")
def update_shipment(
    shipment_id: int, 
    shipment_update: ShipmentUpdate, 
    db: Session = Depends(get_db)
):

    updated_shipment = update_shipment_service(
        db=db, 
        shipment_id=shipment_id, 
        shipment_update=shipment_update
    )
    return {
        "message": "Update shipment successfully",
        "data": updated_shipment
    }