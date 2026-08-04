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
    product_ci = relationship("Product", back_populates="cart_items")