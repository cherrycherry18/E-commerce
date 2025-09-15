from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db
import crud, schemas

router = APIRouter()

@router.post("/add", response_model=schemas.CartItemResponse)
def add_to_cart(
    user_id: int,
    item: schemas.CartItemCreate,
    db: Session = Depends(get_db)
):
    """Add item to user's cart"""
    # Verify user exists
    user = crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Verify product exists
    product = crud.get_product(db, item.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    return crud.add_to_cart(db, user_id, item)

@router.get("/{user_id}", response_model=list[schemas.CartItemResponse])
def get_cart_for_user(user_id: int, db: Session = Depends(get_db)):
    """Get user's cart items"""
    # Verify user exists
    user = crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return crud.get_cart_for_user(db, user_id)

@router.put("/{user_id}/update")
def update_cart_item_quantity(
    user_id: int,
    product_id: int,
    quantity: int,
    db: Session = Depends(get_db)
):
    """Update quantity of a cart item"""
    if quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be greater than 0")
    
    cart_item = crud.update_cart_item_quantity(db, user_id, product_id, quantity)
    if not cart_item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    
    return {"status": "success", "message": "Cart item updated"}

@router.delete("/{user_id}/remove/{product_id}")
def remove_from_cart(
    user_id: int,
    product_id: int,
    db: Session = Depends(get_db)
):
    """Remove item from user's cart"""
    success = crud.remove_cart_item(db, user_id, product_id)
    if not success:
        raise HTTPException(status_code=404, detail="Cart item not found")
    
    return {"status": "success", "message": "Item removed from cart"}

@router.delete("/{user_id}/clear")
def clear_cart(user_id: int, db: Session = Depends(get_db)):
    """Clear all items from user's cart"""
    crud.clear_cart(db, user_id)
    return {"status": "success", "message": "Cart cleared"}
