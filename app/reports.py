from fastapi import APIRouter
from app.database import ReportingSession
from app.models import (
    SalesReport,
    CustomerReport,
    ProductReport,
    AuditLog
)

router = APIRouter(prefix="/reports", tags=["Reports"])


def get_db():
    db = ReportingSession()
    try:
        return db
    except Exception:
        db.close()
        raise


@router.get("/sales")
def sales_report():
    db = get_db()
    try:
        return db.query(SalesReport).all()
    finally:
        db.close()


@router.get("/customers")
def customer_report():
    db = get_db()
    try:
        return db.query(CustomerReport).all()
    finally:
        db.close()


@router.get("/products")
def product_report():
    db = get_db()
    try:
        return db.query(ProductReport).all()
    finally:
        db.close()


@router.get("/audit")
def audit_report():
    db = get_db()
    try:
        return db.query(AuditLog).all()
    finally:
        db.close()