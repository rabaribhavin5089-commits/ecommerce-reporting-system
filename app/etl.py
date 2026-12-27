from datetime import datetime
from decimal import Decimal
from collections import defaultdict

from app.database import SourceSession, ReportingSession
from app.models import (
    Customer, Product, Order, OrderItem, Payment,
    SalesReport, CustomerReport, ProductReport, AuditLog
)


def run_etl():
    source_db = SourceSession()
    reporting_db = ReportingSession()

    try:
        # Read source data
        customers = source_db.query(Customer).all()
        products = source_db.query(Product).all()
        orders = source_db.query(Order).all()
        items = source_db.query(OrderItem).all()
        payments = source_db.query(Payment).all()

        # Clear old reporting data before refreshing
        reporting_db.query(SalesReport).delete()
        reporting_db.query(CustomerReport).delete()
        reporting_db.query(ProductReport).delete()

        # Customer report calculations
        customer_orders = defaultdict(int)
        customer_spending = defaultdict(Decimal)

        for order in orders:
            customer_orders[order.customer_id] += 1

            if order.status == "Completed":
                customer_spending[order.customer_id] += Decimal(
                    str(order.total_amount)
                )

        for customer in customers:
            reporting_db.add(CustomerReport(
                customer_id=customer.id,
                customer_name=customer.name,
                total_orders=customer_orders[customer.id],
                total_spent=customer_spending[customer.id]
            ))

        # Product report calculations
        product_quantity = defaultdict(int)
        product_revenue = defaultdict(Decimal)

        completed_order_ids = {
            order.id for order in orders
            if order.status == "Completed"
        }

        for item in items:
            if item.order_id in completed_order_ids:
                product_quantity[item.product_id] += item.quantity
                product_revenue[item.product_id] += (
                    Decimal(str(item.price)) * item.quantity
                )

        for product in products:
            reporting_db.add(ProductReport(
                product_id=product.id,
                product_name=product.name,
                total_quantity_sold=product_quantity[product.id],
                total_revenue=product_revenue[product.id]
            ))

        # Sales report calculations
        daily_orders = defaultdict(list)

        for order in orders:
            report_date = order.order_date or datetime.now()
            daily_orders[report_date.date()].append(order)

        paid_payments = defaultdict(Decimal)

        for payment in payments:
            if payment.payment_status == "Paid":
                matching_order = next(
                    (o for o in orders if o.id == payment.order_id), None
                )
                if matching_order:
                    paid_payments[matching_order.order_date.date()] += (
                        Decimal(str(payment.amount))
                    )

        for day, day_orders in daily_orders.items():
            total_sales = sum(
                (
                    Decimal(str(o.total_amount))
                    for o in day_orders
                    if o.status == "Completed"
                ),
                Decimal("0")
            )

            reporting_db.add(SalesReport(
                report_date=datetime.combine(day, datetime.min.time()),
                total_orders=len(day_orders),
                total_sales=total_sales,
                total_payments=paid_payments[day]
            ))

        # Audit log
        for table_name in [
            "sales_reports",
            "customer_reports",
            "product_reports"
        ]:
            reporting_db.add(AuditLog(
                table_name=table_name,
                record_id=0,
                action="ETL_REFRESH",
                old_value="Previous reporting data",
                new_value="Reporting data refreshed successfully",
                changed_by="system"
            ))

        reporting_db.commit()

        print("ETL completed successfully!")
        print(f"Customers processed: {len(customers)}")
        print(f"Products processed: {len(products)}")
        print(f"Orders processed: {len(orders)}")
        print(f"Order items processed: {len(items)}")
        print(f"Payments processed: {len(payments)}")
        print("Reporting tables refreshed successfully!")
        print("Audit logs created successfully!")

    except Exception as e:
        reporting_db.rollback()
        print("ETL failed:", e)

    finally:
        source_db.close()
        reporting_db.close()


if __name__ == "__main__":
    run_etl()