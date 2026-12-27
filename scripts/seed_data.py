from decimal import Decimal
from app.database import SourceSession
from app.models import Customer, Product, Order, OrderItem, Payment


def seed_data():
    db = SourceSession()

    try:
        # Avoid duplicate sample data
        if db.query(Customer).first():
            print("Sample data already exists!")
            return

        customers = [
            Customer(name="Rahul Patel", email="rahul@gmail.com", city="Vadodara"),
            Customer(name="Amit Shah", email="amit@gmail.com", city="Ahmedabad"),
            Customer(name="Neha Desai", email="neha@gmail.com", city="Surat"),
            Customer(name="Priya Mehta", email="priya@gmail.com", city="Rajkot"),
            Customer(name="Karan Joshi", email="karan@gmail.com", city="Vadodara"),
        ]

        products = [
            Product(name="Kurti", category="Ethnic Wear", price=Decimal("799"), stock=50),
            Product(name="Saree", category="Ethnic Wear", price=Decimal("1499"), stock=30),
            Product(name="Lehenga", category="Ethnic Wear", price=Decimal("2999"), stock=20),
            Product(name="Dupatta", category="Accessories", price=Decimal("499"), stock=40),
            Product(name="Dress", category="Western Wear", price=Decimal("1199"), stock=25),
        ]

        db.add_all(customers + products)
        db.commit()

        orders = [
            Order(customer_id=1, status="Completed", total_amount=Decimal("1598")),
            Order(customer_id=2, status="Completed", total_amount=Decimal("1499")),
            Order(customer_id=3, status="Pending", total_amount=Decimal("2999")),
            Order(customer_id=4, status="Completed", total_amount=Decimal("998")),
            Order(customer_id=5, status="Completed", total_amount=Decimal("1199")),
        ]

        db.add_all(orders)
        db.commit()

        items = [
            OrderItem(order_id=1, product_id=1, quantity=2, price=Decimal("799")),
            OrderItem(order_id=2, product_id=2, quantity=1, price=Decimal("1499")),
            OrderItem(order_id=3, product_id=3, quantity=1, price=Decimal("2999")),
            OrderItem(order_id=4, product_id=4, quantity=2, price=Decimal("499")),
            OrderItem(order_id=5, product_id=5, quantity=1, price=Decimal("1199")),
        ]

        payments = [
            Payment(order_id=1, amount=Decimal("1598"), payment_method="UPI", payment_status="Paid"),
            Payment(order_id=2, amount=Decimal("1499"), payment_method="Card", payment_status="Paid"),
            Payment(order_id=3, amount=Decimal("2999"), payment_method="UPI", payment_status="Pending"),
            Payment(order_id=4, amount=Decimal("998"), payment_method="Cash", payment_status="Paid"),
            Payment(order_id=5, amount=Decimal("1199"), payment_method="Card", payment_status="Paid"),
        ]

        db.add_all(items + payments)
        db.commit()

        print("5 Customers inserted successfully!")
        print("5 Products inserted successfully!")
        print("5 Orders inserted successfully!")
        print("5 Order Items inserted successfully!")
        print("5 Payments inserted successfully!")

    except Exception as e:
        db.rollback()
        print("Error:", e)

    finally:
        db.close()


if __name__ == "__main__":
    seed_data()