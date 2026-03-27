from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.deps import get_current_user
from app.models import CartItem, Order, OrderItem, User
from app.schemas import OrderCreate, OrderOut

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.get("/", response_model=list[OrderOut])
def list_my_orders(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return (
        db.query(Order)
        .options(joinedload(Order.items).joinedload(OrderItem.product))
        .filter(Order.user_id == current_user.id)
        .order_by(Order.created_at.desc())
        .all()
    )


@router.post("/checkout", response_model=OrderOut, status_code=201)
def checkout(payload: OrderCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    cart_items = (
        db.query(CartItem)
        .options(joinedload(CartItem.product))
        .filter(CartItem.user_id == current_user.id)
        .all()
    )
    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    order = Order(user_id=current_user.id, shipping_address=payload.shipping_address, status="paid")
    db.add(order)
    total = 0.0

    for cart_item in cart_items:
        product = cart_item.product
        if product.stock < cart_item.quantity:
            raise HTTPException(status_code=400, detail=f"Insufficient stock for {product.name}")
        product.stock -= cart_item.quantity
        line_total = product.price * cart_item.quantity
        total += line_total

        order_item = OrderItem(
            order=order,
            product_id=product.id,
            quantity=cart_item.quantity,
            unit_price=product.price,
        )
        db.add(order_item)
        db.delete(cart_item)

    order.total_amount = total
    db.commit()
    db.refresh(order)

    return (
        db.query(Order)
        .options(joinedload(Order.items).joinedload(OrderItem.product))
        .filter(Order.id == order.id)
        .first()
    )
