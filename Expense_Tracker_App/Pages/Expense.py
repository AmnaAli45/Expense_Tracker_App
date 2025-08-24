import streamlit as st
import sqlite3
import pandas as pd
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first to access the dashboard!")
    st.stop() 
else:
    st.title("Manage Your Expenses")
    st.sidebar.title("Money Minder!!!")
    st.sidebar.write("The Expense Tracker")
    st.sidebar.image("logo.png")
    expense_df = pd.read_sql("SELECT * FROM expenses",conn)
    st.dataframe(expense_df)
    choice=st.radio("Choose any option: ",["Add Expense","Edit Expense","Delete Expense"])
# ADD Expense
    date = st.date_input("Enter date: ")
    amount = st.number_input("Enter the amount: ")
    category = st.selectbox("Enter the category:  ",["Grocery","Travel","Outing","Medical_Expense","other"])
    if choice == "Add Expense" :
        if date and amount >0 and category and st.button("Add Expense"):
            try:
                cursor.execute(
                            '''INSERT INTO expenses (date,category,amount ) VALUES(?,?,?) ''',(str(date),category,amount)
                                )
                conn.commit()
                st.success("Expense added Successfully..........")
            except:
                st.error("Must Fill all fields.")
# Edit Expense
    elif choice == "Edit Expense":
        id = st.selectbox("Enter the id of record to delete: ",expense_df['id'])
        if date and amount and category and st.button("Edit Expense"):
            
            
            try:
                cursor.execute(
                            '''UPDATE expenses SET date=?, category=?, amount=?  WHERE id =?  ''',(str(date),category,amount,id)
                                )
                conn.commit()
                st.success("Expense edited Successfully..........")
            except:
                st.error("Id not found.")
# Delete Expense
    elif choice == "Delete Expense":
        id = st.selectbox("Enter the id of record to delete: ",expense_df['id'])
        if st.button("Delete Expense"):
            
            
            try:
                cursor.execute(
                            '''DELETE FROM expenses  WHERE id =?  ''',(id,)
                                )
                conn.commit()
                st.success("Expense deleted Successfully..........")
            except:
                st.error("id not found.")
conn.close()






        