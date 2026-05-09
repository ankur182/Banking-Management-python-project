import streamlit as st
from main import Bank
import base64


st.set_page_config(
    page_title="Bank Management System",
    layout="centered"
)


def add_bg_from_local(image_file):

    with open(image_file, "rb") as image:

        encoded = base64.b64encode(
            image.read()
        ).decode()

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )


add_bg_from_local("asset/bg.jpg")

menu = st.sidebar.selectbox(
    "Select Option",
    [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Show Account Details",
        "Update Account",
        "Delete Account"
    ]
)


# CREATE ACCOUNT
if menu == "Create Account":

    st.subheader("Create New Account")

    name = st.text_input("Full Name")

    age = st.number_input(
        "Age",
        min_value=0,
        step=1
    )

    email = st.text_input("Email")

    pin = st.text_input(
        "4-digit PIN",
        type="password"
    )

    if st.button("Create Account"):

        if not name or not email or not pin:
            st.warning("Please fill all fields")

        else:

            account_number, message = Bank.create_account(
                name,
                int(age),
                email,
                pin
            )

            if account_number:

                st.success(message)

                st.info(
                    f"Your Account Number: {account_number}"
                )

            else:
                st.error(message)


# DEPOSIT
elif menu == "Deposit Money":

    st.subheader("Deposit Money")

    account_number = st.text_input("Account Number")

    pin = st.text_input(
        "PIN",
        type="password"
    )

    amount = st.number_input(
        "Amount",
        min_value=1
    )

    if st.button("Deposit"):

        balance, message = Bank.deposit(
            account_number,
            pin,
            int(amount)
        )

        if balance is not None:

            st.success(message)

            st.info(
                f"Updated Balance: ₹{balance}"
            )

        else:
            st.error(message)


# WITHDRAW
elif menu == "Withdraw Money":

    st.subheader("Withdraw Money")

    account_number = st.text_input("Account Number")

    pin = st.text_input(
        "PIN",
        type="password"
    )

    amount = st.number_input(
        "Amount",
        min_value=1
    )

    if st.button("Withdraw"):

        balance, message = Bank.withdraw(
            account_number,
            pin,
            int(amount)
        )

        if balance is not None:

            st.success(message)

            st.info(
                f"Remaining Balance: ₹{balance}"
            )

        else:
            st.error(message)


# SHOW DETAILS
elif menu == "Show Account Details":

    st.subheader("Account Details")

    account_number = st.text_input(
        "Account Number"
    )

    pin = st.text_input(
        "PIN",
        type="password"
    )

    if st.button("Show Details"):

        user = Bank.find_user(
            account_number,
            pin
        )

        if user:

            user_data = {
                "Name": user["name"],
                "Age": user["age"],
                "Email": user["email"],
                "Account Number": user["account_number"],
                "Balance": user["balance"]
            }

            st.json(user_data)

        else:
            st.error("Invalid account number or PIN")


# UPDATE ACCOUNT
elif menu == "Update Account":

    st.subheader("Update Account Details")

    account_number = st.text_input(
        "Account Number"
    )

    pin = st.text_input(
        "Current PIN",
        type="password"
    )

    new_name = st.text_input(
        "New Name"
    )

    new_age = st.number_input(
        "New Age",
        min_value=0,
        step=1
    )

    new_email = st.text_input(
        "New Email"
    )

    new_pin = st.text_input(
        "New PIN",
        type="password"
    )

    if st.button("Update"):

        success, message = Bank.update_user(
            account_number,
            pin,
            name=new_name if new_name else None,
            age=int(new_age) if new_age > 0 else None,
            email=new_email if new_email else None,
            new_pin=new_pin if new_pin else None
        )

        if success:
            st.success(message)

        else:
            st.error(message)


# DELETE ACCOUNT
elif menu == "Delete Account":

    st.subheader("Delete Account")

    account_number = st.text_input(
        "Account Number"
    )

    pin = st.text_input(
        "PIN",
        type="password"
    )

    if st.button("Delete Account"):

        success, message = Bank.delete_user(
            account_number,
            pin
        )

        if success:
            st.success(message)

        else:
            st.error(message)