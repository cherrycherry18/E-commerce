from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db
import crud, schemas

router = APIRouter()

@router.post("/", response_model=schemas.OrderResponse)
def place_order(
    user_id: int,
    order_data: schemas.OrderCreate,
    db: Session = Depends(get_db)
):
    """Place a new order"""
    # Verify user exists
    user = crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Verify all products exist and get their current prices
    for item in order_data.items:
        product = crud.get_product(db, item.product_id)
        if not product:
            raise HTTPException(status_code=404, detail=f"Product {item.product_id} not found")
        # Update the price to current product price
        item.price = product.price
    
    # Create the order
    order = crud.create_order(db, user_id, order_data)
    
    # Clear user's cart after successful order
    crud.clear_cart(db, user_id)
    
    return order

@router.get("/{user_id}", response_model=list[schemas.OrderResponse])
def get_orders_for_user(user_id: int, db: Session = Depends(get_db)):
    """Get all orders for a user"""
    # Verify user exists
    user = crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return crud.get_orders_for_user(db, user_id)

@router.get("/order/{order_id}", response_model=schemas.OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    """Get a specific order by ID"""
    order = crud.get_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@router.put("/{order_id}/status")
def update_order_status(
    order_id: int,
    status: str,
    db: Session = Depends(get_db)
):
    """Update order status (admin function)"""
    valid_statuses = ["pending", "processing", "shipped", "delivered", "cancelled"]
    if status not in valid_statuses:
        raise HTTPException(status_code=400, detail=f"Invalid status. Must be one of: {valid_statuses}")
    
    order = crud.update_order_status(db, order_id, status)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    return {"status": "success", "message": f"Order status updated to {status}"}

@router.post("/{order_id}/cancel")
def cancel_order(order_id: int, db: Session = Depends(get_db)):
    """Cancel an order if it is not yet delivered or already cancelled"""
    order = crud.get_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if order.status in ["delivered", "cancelled"]:
        raise HTTPException(status_code=400, detail=f"Cannot cancel an order with status '{order.status}'")

    updated = crud.update_order_status(db, order_id, "cancelled")
    return {"status": "success", "message": "Order cancelled", "order_id": updated.id}
