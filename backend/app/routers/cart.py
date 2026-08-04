from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.dependencies.auth import get_current_customer

from backend.app.models import Cart, CartItem, Product,Customer
from backend.app.schemas.cart import CartItemCreate,CartItemUpdate


router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)

#adding the product to the cart api
@router.post("/items", status_code=status.HTTP_201_CREATED)
def add_item_to_cart(
    item_data: CartItemCreate,
    db: Session = Depends(get_db),
    current_customer: Customer = Depends(get_current_customer)
):
    # Check if the product exists
    product = db.query(Product).filter(Product.product_id == item_data.product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    if item_data.quantity > product.stock_quantity:
        raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=f"Only {product.stock_quantity} items available in stock"
        )

    # Check if the customer has a cart, if not create one
    cart = db.query(Cart).filter(Cart.customer_id == current_customer.customer_id).first()
    if not cart:
        cart = Cart(customer_id=current_customer.customer_id)
        db.add(cart)
        db.commit()
        db.refresh(cart)

    # Check if the item already exists in the cart
    existing_item = (
        db.query(CartItem)
        .filter(
            CartItem.cart_id == cart.cart_id,
            CartItem.product_id == item_data.product_id
        )
        .first()
    )

    if existing_item:
        # If the item exists, update the quantity
        
        new_quantity = existing_item.quantity + item_data.quantity

        if new_quantity > product.stock_quantity:
            raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Only {product.stock_quantity} items available in stock"
        )
        existing_item.quantity = new_quantity
       
    else:
        # If the item does not exist, create a new cart item
        new_cart_item = CartItem(
            cart_id=cart.cart_id,
            product_id=item_data.product_id,
            quantity=item_data.quantity,
            added_price=product.price  # Store the price at the time of adding to cart
        )
        db.add(new_cart_item)

    db.commit()

    return {"message": "Item added to cart successfully"}  

#view cart items api
@router.get("/items", status_code=status.HTTP_200_OK)
def view_cart_items(
    db: Session = Depends(get_db),
    current_customer: Customer = Depends(get_current_customer)
):
    cart = db.query(Cart).filter(Cart.customer_id == current_customer.customer_id).first()
    if not cart:
        return {
            "message": "Cart is empty",
            "cart_items": [],
            "total_items": 0,
            "total_quantity": 0,
            "total_price": 0
        }

    cart_items = (
        db.query(CartItem)
        .filter(CartItem.cart_id == cart.cart_id)
        .all()
    )

    if not cart_items:
        return {
            "message": "Cart is empty",
            "cart_items": [],
            "total_items": 0,
            "total_quantity": 0,
            "total_price": 0
        }

    items = []

    for item in cart_items:
        items.append({
            "cart_item_id": item.cart_item_id,
            "product_id": item.product_id,
            "quantity": item.quantity,
            "unit_price": item.added_price,
            "total_price": item.quantity * item.added_price
        })

    return {
        "cart_items": items,
        "total_items": len(cart_items),
        "total_quantity": sum(item.quantity for item in cart_items),
        "total_price": sum(
            item.quantity * item.added_price
            for item in cart_items
        )
    }

#to update the cart item quantity
@router.put("/items/{cart_item_id}", status_code=status.HTTP_200_OK)
def update_cart_item_quantity(
    cart_item_id: UUID,
    item_data: CartItemCreate,
    db: Session = Depends(get_db),
    current_customer: Customer = Depends(get_current_customer)
):
    cart = db.query(Cart).filter(Cart.customer_id == current_customer.customer_id).first()
    if not cart:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cart not found"
        )

    cart_item = (
        db.query(CartItem)
        .filter(
            CartItem.cart_id == cart.cart_id,
            CartItem.cart_item_id == cart_item_id
        )
        .first()
    )

    if not cart_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cart item not found"
        )
    product = (
        db.query(Product)
        .filter(Product.product_id == cart_item.product_id)
        .first()
    )

    if item_data.quantity > product.stock_quantity:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Only {product.stock_quantity} items available in stock"
        )
   
    cart_item.quantity = item_data.quantity

   

    db.commit()
    db.refresh(cart_item)

    return {"message": "Cart item updated successfully"}


#delete cart item api
@router.delete("/items/{cart_item_id}", status_code=status.HTTP_200_OK)
def remove_cart_item(
    cart_item_id: str,
    db: Session = Depends(get_db),
    current_customer: Customer = Depends(get_current_customer)
):
    cart = db.query(Cart).filter(Cart.customer_id == current_customer.customer_id).first()
    if not cart:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cart not found"
        )

    cart_item = (
        db.query(CartItem)
        .filter(
            CartItem.cart_id == cart.cart_id,
            CartItem.cart_item_id == cart_item_id
        )
        .first()
    )

    if not cart_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cart item not found"
        )
    
    

    db.delete(cart_item)
    db.commit()

    return {"message": "Cart item removed successfully"}