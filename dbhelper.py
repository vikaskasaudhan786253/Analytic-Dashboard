import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

class DB:

    def __init__(self):
        ## initilize cursor and connection
        self.conn = None
        self.mycursor = None

        try:
            self.conn = mysql.connector.connect(
                user = os.getenv("USER"),
                host = os.getenv("HOST"),
                password = os.getenv("PASSWORD"),
                database = os.getenv("DB_NAME")
            )

            self.mycursor = self.conn.cursor()
            print("Connection Established")
        except mysql.connector.Error as err:
            print(f"Failed to connect or execute query: {err}")


    def get_revenue(self):

        self.mycursor.execute(
            """
            SELECT SUM(payment_value) AS "total_value"
            FROM payments;
            """
        )

        data = self.mycursor.fetchall()

        return round(data[0][0])

    def get_total_orders(self):

        self.mycursor.execute(
            """
            SELECT COUNT(order_id)
            AS "total_orders"
            FROM orders;
            """
        )
        data = self.mycursor.fetchall()
        return data[0][0]

    def get_unique_customers(self):

        self.mycursor.execute(
            """
            SELECT COUNT(customer_id)
            AS "total_cuntomers"
            FROM customers;
            """
        )

        data = self.mycursor.fetchall()

        return data[0][0]

    def get_avg_order_value(self):

        self.mycursor.execute(
            """
            SELECT sum(payment_value)/COUNT(order_id)
            AS "avg_order_value"
            FROM payments;
            """
        )

        data = self.mycursor.fetchall()

        return round(data[0][0],2)

    def get_total_product_sold(self):

        self.mycursor.execute(
            """
            SELECT COUNT(product_id)
            FROM order_items;
            """
        )

        data = self.mycursor.fetchall()

        return data[0][0]


    def get_avg_customer_review(self):

        self.mycursor.execute(
            """
            SELECT SUM(review_score)/COUNT(review_score)
            FROM order_review;
            """
        )

        data = self.mycursor.fetchall()

        return round(data[0][0], 2)

    def get_delevered_orders(self):

        self.mycursor.execute(
            """
            SELECT COUNT(order_status)
            FROM orders
            WHERE order_status = 'delivered';
            """
        )

        delevered_orders = self.mycursor.fetchall()[0][0]
        total_orders = self.get_total_orders()
        percentage_of_delevered_orders = round((delevered_orders/total_orders)*100, 2)

        return percentage_of_delevered_orders

db = DB()
