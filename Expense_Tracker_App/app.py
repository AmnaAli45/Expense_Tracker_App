import sqlite3
import streamlit as st
#Creating Database Connection
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()
#Creating Tables in Database
try:
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date DATETIME,
        category TEXT,
        amount REAL
    )
    ''')
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS income (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date DATETIME,
        amount REAL,
        source TEXT,
        category TEXT
    )
    ''')
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS user (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        UserName TEXT,
        Password TEXT
        )
    ''')

    conn.commit()
except Exception as e:
    st.error(e)

# Handling session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = None

st.sidebar.title("Money Minder!!!")
st.sidebar.write("The Expense Tracker")
st.sidebar.image("logo.png")
selection = st.sidebar.selectbox("choose any one to continue: ", ["Sign Up", "Log in"])
# Creating Sign UP and Log in page        
if selection == "Sign Up":
    st.header("Create a new account: ")
    username=st.text_input("Enter UserName: ")
    password=st.text_input("Enter Password: ",type='password')
    if st.button("Sign Up"):
        if username and password:
            try:
                cursor.execute(
                    '''INSERT INTO user (UserName,Password ) VALUES(?,?) ''',(username,password)
                        )
                conn.commit()
                st.success("Account created Successfully..........")
            except:
                st.error("Username already exists.")

elif selection == "Log in":
        st.header("Enter username and password to log in to your account.")
        username=st.text_input("Enter UserName: ")
        password=st.text_input("Enter Password: ",type='password')
        if st.button("Log In"):
            if username and password:
                try:
                    cursor.execute(
                                '''
                         SELECT Password FROM user WHERE UserName =?
                                ''',(username,)
                            )
                    prev_password= cursor.fetchone()
                    if prev_password[0] == password:
                        st.session_state.logged_in = True
                        st.session_state.username = username
                        st.success("Logged in successfully.")
                        
                except:
                            st.error("Invalid Username or Password.")

conn.close()
