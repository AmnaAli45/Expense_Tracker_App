import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import sqlite3
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first to access the dashboard!")
    st.stop()
    st.session_state.page = "login" 
else:
    st.title("Welcome to Money Minder dashboard")
    st.sidebar.title("Money Minder!!!")
    st.sidebar.write("The Expense Tracker")
    st.sidebar.image("logo.png")

    income_df = pd.read_sql("SELECT * FROM income",conn)
    expense_df = pd.read_sql("SELECT * FROM expenses",conn)
# Income statics
    if st.button("Show Income Details"):
        st.write(income_df)
        st.write(income_df.describe())
        st.button("Show Expense Details")
# Expense statics        
    elif st.button("Show Expense Details"):
        st.write(expense_df)
        st.write(expense_df.describe())
# showing income and expense summary 
    total_income = income_df['amount'].sum()
    total_expenses = expense_df['amount'].sum()
    balance = total_income - total_expenses
    col1, col2, col3 = st.columns(3)
    col1.metric(f"Total Income", f"${total_income}")
    col2.metric("Total Expenses", f"${total_expenses}")
    col3.metric("Balance", f"${balance}")

# Dily income and expense plot 

    plt.figure(figsize=(10,4))
    plt.subplot(1,2,1)
    plt.plot(income_df["date"],income_df["amount"],color='g')
    plt.xlabel("Date")
    plt.ylabel("Amount")
    plt.title("Daily Income")
    plt.subplot(1,2,2)
    plt.plot(expense_df["date"],expense_df["amount"],color='g')
    plt.xlabel("Date")
    plt.ylabel("Amount")
    plt.title("Daily Expense")
    st.pyplot(plt)

# Showing income and expense by category 
    income_by_category = income_df.groupby("source")["amount"].sum()
    expense_by_category = expense_df.groupby("category")["amount"].sum()
    plt.figure(figsize=(10,4))
    c=["g","r","y","orange","b"]
    plt.subplot(1,2,1)
    plt.pie(income_by_category ,colors=c,radius=1,autopct="%0.1f%%",labels=income_by_category.index)
    #plt.pie(radius = 0.5)
    plt.title("Income Category")
    plt.subplot(1,2,2)
    plt.pie(expense_by_category,autopct="%0.1f%%",colors=c,labels=expense_by_category.index)
    #plt.pie(radius = 0.5)
    plt.title("Expense Category")
    st.pyplot(plt)
# Income vs Source
    plt.figure(figsize=(10,5))
    plt.title("Income vs Source")
    sns.barplot(x="date",y="amount",hue="source",data=income_df)
    st.pyplot(plt)

# Expense vs Category 
    plt.figure(figsize=(10,5))
    plt.title("Expense vs Category")
    sns.barplot(x="date",y="amount",hue="category",data=expense_df)
    st.pyplot(plt)
    
# Downloading income and expnese reports
st.header("Download  Reports")
export = st.text_input("Enter file name",key="export_filename")
if st.button("Export Income Report"):
        if export :
            file_name = export + '.csv'
            income_df.to_csv(export)
            st.success(f"{export} is downloaded successfully!!!!!!!!!!")
        else:
            st.error("Please enter file name")
if st.button("Download Expense Report"):
        if export :
            file_name = export + '.csv'
            expense_df.to_csv(export)
            st.success(f"{export} is downloaded successfully!!!!!!!!!!")
        else:
            st.error("Please enter file name")



conn.close()










