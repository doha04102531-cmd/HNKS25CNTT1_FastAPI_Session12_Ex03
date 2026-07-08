from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models import ShipmentModel
from schema import ShipmentUpdate

def update_shipment_service(db: Session, shipment_id: int, shipment_update: ShipmentUpdate):
    # 1. Tìm đơn giao hàng theo id
    shipment = db.query(ShipmentModel).filter(ShipmentModel.id == shipment_id).first()
    
    # 2. Nếu không tìm thấy, trả về lỗi 404
    if not shipment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Shipment with id {shipment_id} not found"
        )
    
    # 3. Nếu tìm thấy, cập nhật dữ liệu mới
    shipment.receiver_name = shipment_update.receiver_name
    shipment.delivery_address = shipment_update.delivery_address
    
    # 4. Gọi db.commit()
    db.commit()
    
    # 5. Gọi db.refresh() để lấy dữ liệu mới nhất
    db.refresh(shipment)
    
    # 6. Trả về đơn giao hàng sau khi cập nhật
    return shipment