from sqlalchemy import (
    Column, Integer, String, Float, DateTime,
    ForeignKey, Numeric, Text, Index
)
from sqlalchemy.sql import func

from app.database import SourceBase, ReportingBase


# SOURCE DATABASE MODELS

class Customer(SourceBase):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    city = Column(String(100))
    created_at = Column(DateTime, server_default=func.now())


class Product(SourceBase):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    category = Column(String(100))
    price = Column(Numeric(10, 2), nullable=False)
    stock = Column(Integer, default=0)


class Order(SourceBase):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"))
    order_date = Column(DateTime, server_default=func.now())
    status = Column(String(50), default="Pending")
    total_amount = Column(Numeric(12, 2), nullable=False)


class OrderItem(SourceBase):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer, nullable=False)
    price = Column(Numeric(10, 2), nullable=False)


class Payment(SourceBase):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    amount = Column(Numeric(12, 2), nullable=False)
    payment_method = Column(String(50))
    payment_status = Column(String(50))
    payment_date = Column(DateTime, server_default=func.now())


# REPORTING DATABASE MODELS

class SalesReport(ReportingBase):
    __tablename__ = "sales_reports"

    id = Column(Integer, primary_key=True, index=True)
    report_date = Column(DateTime, index=True)
    total_orders = Column(Integer, default=0)
    total_sales = Column(Numeric(14, 2), default=0)
    total_payments = Column(Numeric(14, 2), default=0)


class CustomerReport(ReportingBase):
    __tablename__ = "customer_reports"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, index=True)
    customer_name = Column(String(100))
    total_orders = Column(Integer, default=0)
    total_spent = Column(Numeric(14, 2), default=0)


class ProductReport(ReportingBase):
    __tablename__ = "product_reports"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, index=True)
    product_name = Column(String(150))
    total_quantity_sold = Column(Integer, default=0)
    total_revenue = Column(Numeric(14, 2), default=0)


# AUDIT LOG

class AuditLog(ReportingBase):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    table_name = Column(String(100), nullable=False)
    record_id = Column(Integer, nullable=False)
    action = Column(String(50), nullable=False)
    old_value = Column(Text)
    new_value = Column(Text)
    changed_by = Column(String(100))
    changed_at = Column(DateTime, server_default=func.now())