import streamlit as st
from hello import bank

st.set_page_config(
    page_title="DVS Bank",
    page_icon="🏦",
    layout="centered"
)

user = bank()

st.title("🏦 DVS Bank")
st.write("Simple Banking System using Streamlit")

menu = st.sidebar.selectbox(
    "Choose Service",
    [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Account Details",
        "Update Details",
        "Delete Account"
    ]
)

# ---------------- CREATE ACCOUNT ---------------- #

if menu == "Create Account":

    st.header("Create New Account")

    name = st.text_input("Enter Name")
    age = st.number_input("Enter Age", min_value=1, step=1)
    email = st.text_input("Enter Email")
    pin = st.text_input("Enter 4 Digit PIN", type="password")

    if st.button("Create Account"):

        success, result = user.createaccount(name, age, email, pin)

        if success:
            st.success("Account Created Successfully")
            st.write("### Account Details")
            st.write(f"**Name:** {result['name']}")
            st.write(f"**Age:** {result['age']}")
            st.write(f"**Email:** {result['email']}")
            st.write(f"**Account No:** {result['accountno']}")
            st.write(f"**Balance:** ₹{result['balance']}")
        else:
            st.error(result)

# ---------------- DEPOSIT ---------------- #

elif menu == "Deposit Money":

    st.header("Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Deposit Amount", min_value=1, step=1)

    if st.button("Deposit"):

        success, message = user.moneydeposit(acc, pin, amount)

        if success:
            st.success(message)
        else:
            st.error(message)

# ---------------- WITHDRAW ---------------- #

elif menu == "Withdraw Money":

    st.header("Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Withdraw Amount", min_value=1, step=1)

    if st.button("Withdraw"):

        success, message = user.moneywithdraw(acc, pin, amount)

        if success:
            st.success(message)
        else:
            st.error(message)

# ---------------- ACCOUNT DETAILS ---------------- #

elif menu == "Account Details":

    st.header("Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show Details"):

        success, result = user.details(acc, pin)

        if success:
            st.write("### Account Information")
            st.write(f"**Name:** {result['name']}")
            st.write(f"**Age:** {result['age']}")
            st.write(f"**Email:** {result['email']}")
            st.write(f"**Account No:** {result['accountno']}")
            st.write(f"**Balance:** ₹{result['balance']}")
        else:
            st.error(result)

# ---------------- UPDATE DETAILS ---------------- #

elif menu == "Update Details":

    st.header("Update Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("Current PIN", type="password")

    st.write("Leave any field empty if you don't want to change it.")

    name = st.text_input("New Name")
    email = st.text_input("New Email")
    newpin = st.text_input("New PIN", type="password")

    if st.button("Update"):

        success, message = user.updatedetails(
            acc,
            pin,
            name,
            email,
            newpin
        )

        if success:
            st.success(message)
        else:
            st.error(message)

# ---------------- DELETE ACCOUNT ---------------- #

elif menu == "Delete Account":

    st.header("Delete Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete Account"):

        success, message = user.delete(acc, pin)

        if success:
            st.success(message)
        else:
            st.error(message)