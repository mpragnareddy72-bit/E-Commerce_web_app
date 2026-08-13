from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  #this import is for allowing backend local host permission to front end


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  #this local host is my front end local host
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/")
def home():
    return {"message": "Welcome"}

#REGISTERING THE ROUTER FOR CUSTOMER ENDPOINTS
from backend.app.routers import customer
app.include_router(customer.router)

#REGISTERING THE ROUTER FOR ADMIN ENDPOINTS
from backend.app.routers import admin

app.include_router(admin.router)

#REGISTERING THE ROUTER FOR CATEGORY ENDPOINTS
from backend.app.routers import categories

app.include_router(categories.router)

#REGISTERING THE ROUTER FOR PRODUCT ENDPOINTS
from backend.app.routers import products

app.include_router(products.router)

#REGISTERING THE ROUTER FOR PRODUCT IMAGES ENDPOINTS
from backend.app.routers import product_image

app.include_router(product_image.router)

#REGISTERING THE ROUTER FOR CUSTOMER PRODUCT ENDPOINTS
from backend.app.routers import customer_product

app.include_router(customer_product.router)

#REGISTERING THE ROUTER FOR CART ENDPOINTS
from backend.app.routers import cart
app.include_router(cart.router)

#REGISTERING THE ROUTER FOR ORDER ENDPOINTS
from backend.app.routers import customer_address
app.include_router(customer_address.router)

#REGISTERING THE ROUTER FOR ORDER ENDPOINTS
from backend.app.routers import orders
app.include_router(orders.router)

#REGISTERING THE ROUTER FOR PAYMENT ENDPOINTS
from backend.app.routers import payment
app.include_router(payment.router)

#REGISTERING THE ROUTER FOR ADMIN_ORDER END POINTS
from backend.app.routers import admin_order
app.include_router(admin_order.router)

#registering the router for shipment end pints
from backend.app.routers import shipment
app.include_router(shipment.router)

#registering the router for customer shipment end points
from backend.app.routers import customer_shipment
app.include_router(customer_shipment.router)