import mysql.connector as mysql
from contextlib import closing
import os

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "ecommerce")
}

# =====================================
# DB CONNECTION
# =====================================

def get_connection():
    return mysql.connect(**DB_CONFIG)


# =====================================
# GET ORDER
# =====================================

def get_order(order_id):
    query = """
            SELECT order_id, customer_name, product_name, order_status
            FROM orders
            WHERE order_id = %s
            """
    with closing(get_connection()) as connection:
        with closing(connection.cursor()) as cursor:
            cursor.execute(query, (order_id,))
            order = cursor.fetchone()

            if not order:
                return "Order Not Found"

            return {
                "order_id": order[0],
                "customer_name": order[1],
                "product_name": order[2],
                "order_status": order[3]
            }


# =====================================
# CANCEL ORDER
# =====================================

def cancel_order(order_id):
    select_query = """
            SELECT order_status 
            FROM orders
            WHERE order_id = %s
            """

    update_query = """
                    UPDATE orders
                    SET order_status = "Cancelled"
                    WHERE order_id = %s 
                    """

    with closing(get_connection()) as connection:
        with closing(connection.cursor()) as cursor:
            # get order current status
            cursor.execute(select_query, (order_id,))
            order = cursor.fetchone()

            if not order:
                return "Order Not Found"

            status = order[0].strip().lower()

            # validate order status
            if status == "delivered":
                return "Order Cannot be Cancelled because it is already delivered"

            if status == "cancelled":
                return "Order Cannot be Cancelled because it is already cancelled"

            if status.lower() == "shipped":
                return "Order is already shipped"
            
            # update order status
            cursor.execute(update_query, (order_id,))
            connection.commit()

            return "Order cancelled successfully"
