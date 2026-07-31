from sqlalchemy import Column, DateTime, ForeignKey, Integer, Numeric, String,UUID,func ,text
from app.database import Base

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
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())



class ProductCategory(Base):
    __tablename__ = "product_category"

    category_code = Column(String(6), primary_key=True, nullable=False)
    category_name = Column(String(100), nullable=False, unique=True, index=True)
    description = Column(String(500))
    image_url = Column(String(255))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now()
)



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


class Product(Base):
    __tablename__ = "product"

    product_id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    product_name = Column(String(100), nullable=False, index=True)
    category_code = Column(String(6),ForeignKey("product_category.category_code"), nullable=False)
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