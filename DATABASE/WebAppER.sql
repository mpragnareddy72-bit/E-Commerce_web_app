CREATE TABLE "admin" (
  "admin_id" SERIAL PRIMARY KEY,
  "first_name" varchar NOT NULL,
  "last_name" varchar NOT NULL,
  "email" varchar UNIQUE NOT NULL,
  "phone_number" varchar UNIQUE,
  "password_hash" varchar(255) NOT NULL,
  "role" varchar DEFAULT 'ADMIN',
  "created_at" timestamp,
  "updated_at" timestamp
);

CREATE TABLE "product_category" (
  "category_code" SERIAL PRIMARY KEY,
  "category_name" varchar NOT NULL,
  "description" text,
  "image_url" varchar,
  "created_at" timestamp,
  "updated_at" timestamp
);

CREATE TABLE "product" (
  "product_id" uuid PRIMARY KEY,
  "product_name" varchar NOT NULL,
  "category_code" varchar(4) NOT NULL,
  "brand" varchar,
  "description" text,
  "mrp" decimal(10,2) NOT NULL,
  "price" decimal(10,2) NOT NULL,
  "quantity" decimal(10,2) NOT NULL,
  "unit" varchar NOT NULL,
  "stock_quantity" int NOT NULL,
  "availability" varchar NOT NULL,
  "created_at" timestamp,
  "updated_at" timestamp
);

CREATE TABLE "product_image" (
  "image_id" uuid PRIMARY KEY,
  "product_id" uuid NOT NULL,
  "image_url" varchar NOT NULL,
  "is_primary" boolean DEFAULT false,
  "created_at" timestamp
);

CREATE TABLE "customer" (
  "customer_id" uuid PRIMARY KEY,
  "first_name" varchar(50),
  "last_name" varchar(50),
  "email" varchar(100) UNIQUE NOT NULL,
  "phone_number" varchar(15) UNIQUE NOT NULL,
  "password_hash" varchar(255) NOT NULL,
  "status" varchar(20) NOT NULL,
  "created_at" timestamp,
  "updated_at" timestamp
);

CREATE TABLE "customer_address" (
  "address_id" uuid PRIMARY KEY,
  "customer_id" uuid NOT NULL,
  "address_type" varchar(20),
  "house_no" varchar(50),
  "street" varchar(100),
  "area" varchar(100),
  "landmark" varchar(100),
  "city" varchar(50),
  "state" varchar(50),
  "pincode" varchar(10),
  "is_default" boolean DEFAULT false,
  "created_at" timestamp,
  "updated_at" timestamp
);

CREATE TABLE "cart" (
  "cart_id" uuid PRIMARY KEY,
  "customer_id" uuid UNIQUE NOT NULL,
  "cart_status" varchar(20) DEFAULT 'ACTIVE',
  "created_at" timestamp,
  "updated_at" timestamp
);

CREATE TABLE "cart_item" (
  "cart_item_id" uuid PRIMARY KEY,
  "cart_id" uuid NOT NULL,
  "product_id" uuid NOT NULL,
  "quantity" int NOT NULL,
  "added_price" decimal(10,2),
  "created_at" timestamp,
  "updated_at" timestamp
);

CREATE TABLE "orders" (
  "order_id" uuid PRIMARY KEY,
  "customer_id" uuid NOT NULL,
  "delivery_address_id" uuid NOT NULL,
  "order_date" timestamp,
  "total_amount" decimal(10,2),
  "discount_amount" decimal(10,2),
  "delivery_fee" decimal(10,2),
  "order_status" varchar(30) NOT NULL,
  "payment_status" varchar(30),
  "order_notes" varchar(255),
  "created_at" timestamp,
  "updated_at" timestamp
);

CREATE TABLE "order_item" (
  "order_item_id" uuid PRIMARY KEY,
  "order_id" uuid NOT NULL,
  "product_id" uuid NOT NULL,
  "product_name" varchar(100),
  "quantity" int NOT NULL,
  "price_at_purchase" decimal(10,2) NOT NULL,
  "subtotal" decimal(10,2) NOT NULL,
  "item_status" varchar(30),
  "created_at" timestamp,
  "updated_at" timestamp
);

CREATE TABLE "payment" (
  "payment_id" uuid PRIMARY KEY,
  "order_id" uuid UNIQUE NOT NULL,
  "payment_method" varchar(30),
  "payment_status" varchar(30) NOT NULL,
  "transaction_id" varchar(100),
  "amount" decimal(10,2),
  "payment_date" timestamp,
  "created_at" timestamp,
  "updated_at" timestamp
);

CREATE TABLE "shipment" (
  "shipment_id" uuid PRIMARY KEY,
  "order_id" uuid UNIQUE NOT NULL,
  "courier_name" varchar(100) NOT NULL,
  "tracking_number" varchar(100) UNIQUE,
  "shipment_status" varchar(30) NOT NULL,
  "shipped_at" timestamp,
  "delivered_at" timestamp,
  "created_at" timestamp,
  "updated_at" timestamp
);

CREATE UNIQUE INDEX ON "cart_item" ("cart_id", "product_id");

COMMENT ON COLUMN "admin"."admin_id" IS 'Format: A001, A002, A003';

COMMENT ON COLUMN "product_category"."category_code" IS 'Format: C001, C002, C003';

COMMENT ON COLUMN "product"."availability" IS 'ACTIVE, OUT_OF_STOCK, DISCONTINUED';

COMMENT ON COLUMN "customer"."status" IS 'ACTIVE, INACTIVE,BLOCKED';

COMMENT ON COLUMN "orders"."order_status" IS 'PENDING, CONFIRMED, PACKED, SHIPPED, DELIVERED, CANCELLED';

COMMENT ON COLUMN "payment"."payment_method" IS 'COD, UPI, CREDIT_CARD, DEBIT_CARD';

COMMENT ON COLUMN "payment"."payment_status" IS 'PENDING, PAID, FAILED, REFUNDED';

COMMENT ON COLUMN "shipment"."shipment_status" IS 'PENDING, IN_TRANSIT, OUT_FOR_DELIVERY, DELIVERED, RETURNED';

ALTER TABLE "product" ADD FOREIGN KEY ("category_code") REFERENCES "product_category" ("category_code") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "product_image" ADD FOREIGN KEY ("product_id") REFERENCES "product" ("product_id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "customer_address" ADD FOREIGN KEY ("customer_id") REFERENCES "customer" ("customer_id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "cart" ADD FOREIGN KEY ("customer_id") REFERENCES "customer" ("customer_id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "cart_item" ADD FOREIGN KEY ("cart_id") REFERENCES "cart" ("cart_id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "cart_item" ADD FOREIGN KEY ("product_id") REFERENCES "product" ("product_id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "orders" ADD FOREIGN KEY ("customer_id") REFERENCES "customer" ("customer_id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "orders" ADD FOREIGN KEY ("delivery_address_id") REFERENCES "customer_address" ("address_id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "order_item" ADD FOREIGN KEY ("order_id") REFERENCES "orders" ("order_id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "order_item" ADD FOREIGN KEY ("product_id") REFERENCES "product" ("product_id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "payment" ADD FOREIGN KEY ("order_id") REFERENCES "orders" ("order_id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "shipment" ADD FOREIGN KEY ("order_id") REFERENCES "orders" ("order_id") DEFERRABLE INITIALLY IMMEDIATE;
