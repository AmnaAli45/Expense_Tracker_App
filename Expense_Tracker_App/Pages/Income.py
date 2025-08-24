import streamlit as st
import sqlite3
import pandas as pd
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first to access the dashboard!")
    st.stop() 
else:
    st.title("Manage your Income $$$")
    st.sidebar.title("Money Minder!!!")
    st.sidebar.write("The Expense Tracker")
    st.sidebar.image("logo.png")
    income_df = pd.read_sql("SELECT * FROM income",conn)
    st.dataframe(income_df)
    choice=st.radio("Choose any option: ",["Add Income","Edit Income","Delete Income"])
# ADD Income
    date = st.date_input("Enter date: ")
    amount = st.number_input("Enter the amount: ")
    source = st.selectbox("Enter the category:  ",["Salary","Rent","Profit","Gifts","other"])
    if choice == "Add Income" :
        if date and amount >0 and source and st.button("Add Income"):
            try:
                cursor.execute(
                            '''INSERT INTO income (date,source,amount ) VALUES(?,?,?) ''',(str(date),source,amount)
                                )
                conn.commit()
                st.success("Income added Successfully..........")
            except:
                st.error("Must Fill all fields.")
# Edit Income
    elif choice == "Edit Income":
        id = st.selectbox("Enter the id of record to delete: ",income_df['id'])
        if date and amount and source and st.button("Edit Income"):
            
            
            try:
                cursor.execute(
                            '''UPDATE income SET date=?, source=?, amount=?  WHERE id =?  ''',(str(date),source,amount,id)
                                )
                conn.commit()
                st.success("Income edited Successfully..........")
            except:
                st.error("Id not found.")
# Delete Income
    elif choice == "Delete Income":
        id = st.selectbox("Enter the id of record to delete: ",income_df['id'])
        if st.button("Delete Income"):
            
            
            try:
                cursor.execute(
                            '''DELETE FROM income  WHERE id =?  ''',(id,)
                                )
                conn.commit()
                st.success("Income deleted Successfully..........")
            except:
                st.error("id not found.")
conn.close()






        