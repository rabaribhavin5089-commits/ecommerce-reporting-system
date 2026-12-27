from app.database import SourceSession, ReportingSession
from app.models import (
    Customer, Product, Order,
    CustomerReport, ProductReport
)


def check_consistency():
    source = SourceSession()
    reporting = ReportingSession()

    try:
        source_customers = source.query(Customer).count()
        report_customers = reporting.query(CustomerReport).count()

        source_products = source.query(Product).count()
        report_products = reporting.query(ProductReport).count()

        source_orders = source.query(Order).count()

        print("SOURCE CUSTOMERS:", source_customers)
        print("REPORT CUSTOMERS:", report_customers)

        print("SOURCE PRODUCTS:", source_products)
        print("REPORT PRODUCTS:", report_products)

        print("SOURCE ORDERS:", source_orders)

        if source_customers == report_customers and source_products == report_products:
            print("CONSISTENCY CHECK: PASSED")
        else:
            print("CONSISTENCY CHECK: FAILED")

    except Exception as e:
        print("Consistency Error:", e)

    finally:
        source.close()
        reporting.close()


if __name__ == "__main__":
    check_consistency()