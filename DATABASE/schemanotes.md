# Single Seller E-Commerce Database Design

## Overview

This database supports a single-seller e-commerce platform for cosmetic products. The system manages products, customers, carts, orders, payments, and shipments.

## Tables

### Admin

Stores administrator account information used to manage products, categories, orders, payments, and shipments.

**Primary Key:** `admin_id`

---

### Product Category

Stores product categories such as Hair Care, Skin Care, and Body Care.

**Primary Key:** `category_code`

**Relationship:**

* One category can contain many products.

---

### Product

Stores product details including pricing, stock quantity, and availability.

**Primary Key:** `product_id`

**Relationships:**

* Belongs to one product category.
* Can have multiple product images.

---

### Product Image

Stores multiple images for each product.

**Primary Key:** `image_id`

**Relationship:**

* Many images belong to one product.

---

### Customer

Stores customer account information.

**Primary Key:** `customer_id`

**Relationship:**

* One customer can have multiple addresses.
* One customer can have one active cart.
* One customer can place multiple orders.

---

### Customer Address

Stores delivery addresses for customers.

**Primary Key:** `address_id`

**Relationship:**

* Many addresses belong to one customer.

---

### Cart

Stores the active shopping cart of a customer.

**Primary Key:** `cart_id`

**Relationship:**

* One cart belongs to one customer.

---

### Cart Item

Stores products added to a cart.

**Primary Key:** `cart_item_id`

**Relationship:**

* Many cart items belong to one cart.
* Each cart item references one product.

---

### Orders

Stores customer orders.

**Primary Key:** `order_id`

**Relationships:**

* Belongs to one customer.
* Uses one delivery address.
* Contains multiple order items.
* Has one payment record.
* Has one shipment record.

---

### Order Item

Stores products purchased within an order.

**Primary Key:** `order_item_id`

**Relationship:**

* Many order items belong to one order.

---

### Payment

Stores payment information for orders.

**Primary Key:** `payment_id`

**Relationship:**

* One payment belongs to one order.

---

### Shipment

Stores shipment and tracking information.

**Primary Key:** `shipment_id`

**Relationship:**

* One shipment belongs to one order.

## Key Relationships

* Customer → Customer Address (1:M)
* Customer → Orders (1:M)
* Customer → Cart (1:1)
* Product Category → Product (1:M)
* Product → Product Image (1:M)
* Cart → Cart Item (1:M)
* Orders → Order Item (1:M)
* Orders → Payment (1:1)
* Orders → Shipment (1:1)

## Assumptions

* The application follows a single-seller business model.
* A single administrator manages products, categories, orders, payments, and shipments.
* Products may contain multiple images.
* Customers can maintain multiple delivery addresses.
* Each order has one payment record and one shipment record.
