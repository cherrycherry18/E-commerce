from sqlalchemy.orm import Session
from sqlalchemy import and_
import models, schemas
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# --------- Users ----------
def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed = pwd_context.hash(user.password)
    db_user = models.User(username=user.username, email=user.email, password=hashed)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)

# --------- Products ----------
def get_products(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Product).offset(skip).limit(limit).all()

def get_product(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()

def get_products_by_category(db: Session, category: str):
    return db.query(models.Product).filter(models.Product.category == category).all()

def search_products(db: Session, search_term: str):
    return db.query(models.Product).filter(
        models.Product.name.contains(search_term) | 
        models.Product.description.contains(search_term)
    ).all()

def get_categories(db: Session):
    return db.query(models.Product.category).distinct().all()

# --------- Cart ----------
def add_to_cart(db: Session, user_id: int, item: schemas.CartItemCreate):
    existing = db.query(models.Cart).filter(
        and_(models.Cart.user_id == user_id, models.Cart.product_id == item.product_id)
    ).first()
    
    if existing:
        existing.quantity += item.quantity
        db.commit()
        db.refresh(existing)
        return existing
    
    db_cart = models.Cart(user_id=user_id, product_id=item.product_id, quantity=item.quantity)
    db.add(db_cart)
    db.commit()
    db.refresh(db_cart)
    return db_cart

def get_cart_for_user(db: Session, user_id: int):
    return db.query(models.Cart).filter(models.Cart.user_id == user_id).all()

def update_cart_item_quantity(db: Session, user_id: int, product_id: int, quantity: int):
    cart_item = db.query(models.Cart).filter(
        and_(models.Cart.user_id == user_id, models.Cart.product_id == product_id)
    ).first()
    
    if cart_item:
        cart_item.quantity = quantity
        db.commit()
        db.refresh(cart_item)
        return cart_item
    return None

def remove_cart_item(db: Session, user_id: int, product_id: int):
    cart_item = db.query(models.Cart).filter(
        and_(models.Cart.user_id == user_id, models.Cart.product_id == product_id)
    ).first()
    
    if cart_item:
        db.delete(cart_item)
        db.commit()
        return True
    return False

def clear_cart(db: Session, user_id: int):
    db.query(models.Cart).filter(models.Cart.user_id == user_id).delete()
    db.commit()
    return True

# --------- Orders ----------
def create_order(db: Session, user_id: int, order_data: schemas.OrderCreate):
    # Calculate total
    total = sum(item.quantity * item.price for item in order_data.items)
    
    # Create order
    order = models.Order(user_id=user_id, status="pending", total_amount=total)
    db.add(order)
    db.commit()
    db.refresh(order)

    # Create order items
    for item in order_data.items:
        order_item = models.OrderItem(
            order_id=order.id, 
            product_id=item.product_id, 
            quantity=item.quantity,
            price=item.price
        )
        db.add(order_item)

    db.commit()
    db.refresh(order)
    return order

def get_orders_for_user(db: Session, user_id: int):
    return db.query(models.Order).filter(models.Order.user_id == user_id).order_by(models.Order.created_at.desc()).all()

def get_order(db: Session, order_id: int):
    return db.query(models.Order).filter(models.Order.id == order_id).first()

def update_order_status(db: Session, order_id: int, status: str):
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if order:
        order.status = status
        db.commit()
        db.refresh(order)
        return order
    return None
