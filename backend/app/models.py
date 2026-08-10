from sqlalchemy import CHAR, Boolean, Column, DateTime, ForeignKey, Integer, Numeric, String, UniqueConstraint,func ,text
from backend.app.database import Base
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID

class Admin(Base):
    __tablename__ = "admin"

    admin_id = Column(String(4), primary_key=True, index=True, nullable=False)
    first_name = Column(String,  index=True, nullable=False)
    last_name = Column(String, index=True, nullable=False)
    password_hash = Column(String(255)  , nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    phone_number = Column(String, unique=True, index=True,nullable=False)
    role = Column(String, default='ADMIN')
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(),server_default=func.now())



class ProductCategory(Base):
    __tablename__ = "product_category"

    category_code = Column(String(6), primary_key=True, nullable=False)
    category_name = Column(String(100), nullable=False, unique=True, index=True)
    description = Column(String(500))
    image_url = Column(String(255))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())

    products = relationship("Product", back_populates="category")




class Customer(Base):
    __tablename__ = "customer"

    customer_id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    first_name = Column(String(50), nullable=False, index=True)
    last_name = Column(String(50), nullable=False, index=True, )
    email = Column(String(100), unique=True, index=True, nullable=False)
    phone_number = Column(String(15), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    status = Column(String(20), nullable=False, server_default='ACTIVE')
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())

    customer_addresses = relationship("CustomerAddress", back_populates="customer_data", cascade="all, delete-orphan")
    cart = relationship("Cart",back_populates="customer_c",uselist=False, cascade="all, delete-orphan")
    orders = relationship("Orders", back_populates="customer", cascade="all, delete-orphan")

class Product(Base):
    __tablename__ = "product"

    product_id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    product_name = Column(String(100), nullable=False, index=True)
    category_code = Column(String(6),ForeignKey("product_category.category_code" ,ondelete="RESTRICT"), nullable=False)
    brand = Column(String(50))
    description = Column(String(500))
    mrp = Column(Numeric(10, 2), nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    quantity = Column(Numeric(10, 2), nullable=False)
    unit = Column(String(20), nullable=False)
    stock_quantity = Column(Integer, nullable=False)
    availability = Column(String(20), nullable=False, server_default='ACTIVE')
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())
    category = relationship("ProductCategory", back_populates="products")
    images = relationship("ProductImage", back_populates="productimg", cascade="all, delete-orphan")
    cart_items = relationship("CartItem", back_populates="product_cart", cascade="all, delete-orphan")
    order_items = relationship("OrderItem", back_populates="product", cascade="all, delete-orphan")
    
class CustomerAddress(Base):
    __tablename__ = "customer_address"

    address_id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    customer_id = Column(UUID(as_uuid=True), ForeignKey("customer.customer_id",ondelete="CASCADE"), nullable=False, index=True)
    address_type = Column(String(20), nullable=False, server_default='HOME')
    house_no = Column(String(50), nullable=False)
    street = Column(String(100), nullable=False)
    area = Column(String(100), nullable=False)
    landmark = Column(String(100))
    city = Column(String(50),nullable=False)
    state = Column(String(50),nullable=False)
    pincode = Column(CHAR(6),nullable=False)
    is_default = Column(Boolean,nullable=False, server_default='false')
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())
    customer_data = relationship("Customer", back_populates="customer_addresses")   
    orders_address = relationship("Orders", back_populates="customer_address", cascade="all, delete-orphan")
    
class ProductImage(Base):
    __tablename__ = "product_image"

    image_id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    product_id = Column(UUID(as_uuid=True), ForeignKey("product.product_id", ondelete="CASCADE"), nullable=False, index=True)
    image_url = Column(String(255), nullable=False)
    is_primary = Column(Boolean, nullable=False, server_default='false')
    is_active = Column(Boolean,nullable=False,server_default='true')
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    productimg = relationship("Product", back_populates="images")



class Cart(Base):
    __tablename__ = "cart"

    cart_id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    customer_id = Column(UUID(as_uuid=True), ForeignKey("customer.customer_id", ondelete="CASCADE"), nullable=False, unique=True)
    cart_status = Column(String(20), nullable=False, server_default='ACTIVE')
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())

    cart_items_ci = relationship("CartItem", back_populates="cartr", cascade="all, delete-orphan")
    customer_c = relationship("Customer", back_populates="cart", uselist=False)
    
class CartItem(Base):
    __tablename__ = "cart_item"
    __table_args__ = (UniqueConstraint("cart_id","product_id",name="uq_cart_product" ),)
    cart_item_id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    cart_id = Column(UUID(as_uuid=True), ForeignKey("cart.cart_id", ondelete="CASCADE"), nullable=False)
    product_id = Column(UUID(as_uuid=True), ForeignKey("product.product_id", ondelete="CASCADE"), nullable=False)
    quantity = Column(Integer, nullable=False)
    added_price = Column(Numeric(10, 2))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())

    cartr = relationship("Cart", back_populates="cart_items_ci")
    product_cart = relationship("Product", back_populates="cart_items")

    


class Orders(Base):
    __tablename__ = "orders"

    order_id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    customer_id = Column(UUID(as_uuid=True), ForeignKey("customer.customer_id", ondelete="CASCADE"), nullable=False)
    delivery_address_id = Column(UUID(as_uuid=True), ForeignKey("customer_address.address_id", ondelete="CASCADE"), nullable=False)
    order_date = Column(DateTime(timezone=True), server_default=func.now())
    total_amount = Column(Numeric(10, 2))
    discount_amount = Column(Numeric(10, 2))
    delivery_fee = Column(Numeric(10, 2))
    order_status = Column(String(30), nullable=False, server_default='PENDING')
    payment_status = Column(String(30))
    order_notes = Column(String(255))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())

    customer = relationship("Customer", back_populates="orders")
    customer_address = relationship("CustomerAddress", back_populates="orders_address", uselist=False)
    order_items = relationship("OrderItem", back_populates="order")
    payment = relationship("Payment",back_populates="order_payment",uselist=False)
    shipment = relationship(
    "Shipment",
    back_populates="order",
    uselist=False
)

class OrderItem(Base):
    __tablename__ = "order_item"

    order_item_id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    order_id = Column(UUID(as_uuid=True), ForeignKey("orders.order_id", ondelete="CASCADE"), nullable=False)
    product_id = Column(UUID(as_uuid=True), ForeignKey("product.product_id", ondelete="CASCADE"), nullable=False)
    product_name = Column(String(100))
    quantity = Column(Integer, nullable=False)
    price_at_purchase = Column(Numeric(10, 2), nullable=False)
    subtotal = Column(Numeric(10, 2), nullable=False)
    item_status = Column(String(30))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())

    order = relationship("Orders", back_populates="order_items")
    product = relationship("Product", back_populates="order_items")



class Payment(Base):
    __tablename__ = "payment"

    payment_id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    order_id = Column(UUID(as_uuid=True), ForeignKey("orders.order_id", ondelete="CASCADE"), nullable=False, unique=True)
    payment_method = Column(String(30), nullable=False)
    payment_status = Column(String(30), nullable=False, server_default='PENDING')
    transaction_id = Column(String(100))
    amount = Column(Numeric(10, 2))
    payment_date = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())

    order_payment = relationship("Orders", back_populates="payment")



class Shipment(Base):
    __tablename__ = "shipment"
    shipment_id = Column(UUID(as_uuid=True),primary_key= True,server_default=text("gen_random_uuid()"))
    order_id = Column(UUID(as_uuid=True), ForeignKey("orders.order_id", ondelete="CASCADE"), nullable=False, unique=True)
    courier_name = Column(String(100),nullable=False)
    tracking_number = Column(String(100),unique=True,nullable=False)
    shipment_status = Column(String(30),nullable=False,server_default='PENDING')
    shipped_at = Column(DateTime(timezone=True),nullable=False,server_default=func.now())
    delivered_at = Column(DateTime(timezone=True))

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())
    order = relationship(
    "Orders",
    back_populates="shipment"
)