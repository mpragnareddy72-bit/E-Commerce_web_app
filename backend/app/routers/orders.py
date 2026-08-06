from itertools import product

from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, status
from backend.app.database import get_db
from backend.app.models import CartItem, Orders, OrderItem, Product, Customer, CustomerAddress,Cart
from backend.app.schemas.orders import  CheckoutRequest, CheckoutResponse, OrderItemRead, OrderRead
from uuid import UUID

from backend.app.dependencies.auth import get_current_customer

router = APIRouter(prefix="/orders", tags=["Orders"])

@router.post("/checkout", response_model=CheckoutResponse, status_code=status.HTTP_201_CREATED)
def checkout(
    checkout_data: CheckoutRequest,
    db: Session = Depends(get_db),
    current_customer: Customer = Depends(get_current_customer)
):
    # Check if the customer has a cart
    cart = db.query(Cart).filter(Cart.customer_id == current_customer.customer_id).first()
    if not cart :
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cart is empty"
        )
    # Check if the cart has items
    if not cart.cart_items_ci:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cart is empty"
        )

    # Check if the delivery address exists and belongs to the current customer
    delivery_address = (
        db.query(CustomerAddress)
        .filter(
            CustomerAddress.address_id == checkout_data.delivery_address_id,
            CustomerAddress.customer_id == current_customer.customer_id
        )
        .first()
    )
    if not delivery_address:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Delivery address not found"
        )

    # Create a new order
    new_order = Orders(
        customer_id=current_customer.customer_id,
        delivery_address_id=checkout_data.delivery_address_id,
        total_amount=0 , # Will be calculated below
        order_notes=checkout_data.order_notes
   
    )
    try:
        db.add(new_order)
        db.flush()  # Flush to get the order_id for the order items
        

        total_amount = 0
        order_items_list = []

        for item in cart.cart_items_ci:
            product = db.query(Product).filter(Product.product_id == item.product_id).first()
            if not product:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Product with ID {item.product_id} not found"
                )
            if item.quantity > product.stock_quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Only {product.stock_quantity} items available in stock for product {product.product_name}"
                )
            
            # Create an order item
            order_item = OrderItem (
                order_id=new_order.order_id,
                product_id=item.product_id,
                product_name=product.product_name,
                quantity=item.quantity,
                price_at_purchase=product.price,
                subtotal=product.price * item.quantity
            )
            db.add(order_item)
            order_items_list.append(order_item)

            # Update total amount
            total_amount += product.price * item.quantity

            # Reduce stock quantity of the product
            product.stock_quantity -= item.quantity

        # Update the total amount of the order
        new_order.total_amount = total_amount

        # Clear the customer's cart
        db.query(CartItem).filter(CartItem.cart_id == cart.cart_id).delete()
        
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to commit order"
        )

    return CheckoutResponse(
        order_id=new_order.order_id,
        total_amount=new_order.total_amount,
        message="Checkout successful", )


@router.get("/", response_model=list[OrderRead], status_code=status.HTTP_200_OK)
def get_customer_orders(
    db: Session = Depends(get_db),
    current_customer: Customer = Depends(get_current_customer)
):
    orders = (
    db.query(Orders)
    .filter(
        
        Orders.customer_id == current_customer.customer_id
    )
    .all()
)
    

    return orders

@router.get("/{order_id}", response_model=list[OrderItemRead], status_code=status.HTTP_200_OK)
def get_order(
    order_id: UUID,
    db: Session = Depends(get_db),
    current_customer: Customer = Depends(get_current_customer)
):
     # Verify the order exists and belongs to the current customer
    order = (
    db.query(Orders)
    .filter(
        Orders.order_id == order_id,
        Orders.customer_id == current_customer.customer_id
    )
    .first()
)

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    # Get all items for that order
    order_items = (
        db.query(OrderItem)
        .filter(
            OrderItem.order_id == order_id
        )
        .all()
    )

    return order_items

