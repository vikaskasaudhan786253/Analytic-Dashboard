import streamlit as st
from dbhelper import DB

db = DB()


st.sidebar.title("Hello Vikas Kasaudhan")

st.write("Total Revenue")

total_reveneu = db.get_revenue()

if total_reveneu > 1000000:
    st.write(str(round(total_reveneu/1000000, 2)),"M$")
elif total_reveneu > 1000:
    st.write(str(round(total_reveneu/1000, 2)), "K$")
else:
    st.write(str(total_reveneu),"$")

st.write("Total Orders")
total_orders = db.get_total_orders()
if total_orders > 1000000:
    st.write(str(round(total_orders/1000000, 2)),"M")
elif total_orders > 1000:
    st.write(str(round(total_orders/1000, 2)), "K")
else:
    st.write(str(total_orders))


st.write("Total Unique Customers")
total_unique_customers = db.get_unique_customers()
if total_unique_customers > 1000000:
    st.write(str(round(total_unique_customers/1000000, 2)),"M")
elif total_unique_customers > 1000:
    st.write(str(round(total_unique_customers/1000, 2)), "K")
else:
    st.write(str(total_unique_customers))


st.write("Average Order Value")
avg_order_value = db.get_avg_order_value()
if avg_order_value > 1000000:
    st.write(str(round(avg_order_value/1000000, 2)),"M")
elif avg_order_value > 1000:
    st.write(str(round(avg_order_value/1000, 2)), "K")
else:
    st.write(str(avg_order_value))


st.write("Total Product Sold")
total_product_sold = db.get_total_product_sold()
if total_product_sold > 1000000:
    st.write(str(round(total_product_sold/1000000, 2)),"M")
elif total_product_sold > 1000:
    st.write(str(round(total_product_sold/1000, 2)), "K")
else:
    st.write(str(total_product_sold))



st.write("Average Customer Review Score")
avg_custo_review_score = db.get_avg_customer_review()
st.write(avg_custo_review_score)


st.write("Percentage of Delevered Orders")
percent_delevered_orders = db.get_delevered_orders()
st.write(percent_delevered_orders)
