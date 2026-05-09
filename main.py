import json
import random
import string
import hashlib
from pathlib import Path


class Bank:

    DATABASE = "data.json"

    @classmethod
    def load_data(cls):

        if Path(cls.DATABASE).exists():

            with open(cls.DATABASE, "r") as file:
                return json.load(file)

        return []

    @classmethod
    def save_data(cls, data):

        with open(cls.DATABASE, "w") as file:
            json.dump(data, file, indent=4)

    @classmethod
    def hash_pin(cls, pin):

        return hashlib.sha256(str(pin).encode()).hexdigest()

    @classmethod
    def generate_account_number(cls):

        data = cls.load_data()

        existing_accounts = {
            user["account_number"]
            for user in data
        }

        while True:

            chars = (
                random.choices(string.ascii_uppercase, k=3)
                + random.choices(string.digits, k=4)
            )

            random.shuffle(chars)

            account_number = "".join(chars)

            if account_number not in existing_accounts:
                return account_number

    @classmethod
    def create_account(cls, name, age, email, pin):

        if age < 18:
            return None, "Age must be 18 or above"

        if not str(pin).isdigit() or len(str(pin)) != 4:
            return None, "PIN must be exactly 4 digits"

        if "@" not in email or "." not in email:
            return None, "Invalid email address"

        data = cls.load_data()

        account_number = cls.generate_account_number()

        user = {
            "name": name,
            "age": age,
            "email": email,
            "pin": cls.hash_pin(pin),
            "account_number": account_number,
            "balance": 0
        }

        data.append(user)

        cls.save_data(data)

        return account_number, "Account created successfully"

    @classmethod
    def find_user(cls, account_number, pin):

        data = cls.load_data()

        hashed_pin = cls.hash_pin(pin)

        for user in data:

            if (
                user["account_number"] == account_number
                and user["pin"] == hashed_pin
            ):

                return user

        return None

    @classmethod
    def deposit(cls, account_number, pin, amount):

        if amount <= 0:
            return None, "Amount must be positive"

        data = cls.load_data()

        hashed_pin = cls.hash_pin(pin)

        for user in data:

            if (
                user["account_number"] == account_number
                and user["pin"] == hashed_pin
            ):

                user["balance"] += amount

                cls.save_data(data)

                return user["balance"], "Deposit successful"

        return None, "Invalid account number or PIN"

    @classmethod
    def withdraw(cls, account_number, pin, amount):

        if amount <= 0:
            return None, "Amount must be positive"

        data = cls.load_data()

        hashed_pin = cls.hash_pin(pin)

        for user in data:

            if (
                user["account_number"] == account_number
                and user["pin"] == hashed_pin
            ):

                if user["balance"] < amount:
                    return None, "Insufficient balance"

                user["balance"] -= amount

                cls.save_data(data)

                return user["balance"], "Withdrawal successful"

        return None, "Invalid account number or PIN"

    @classmethod
    def update_user(
        cls,
        account_number,
        pin,
        name=None,
        age=None,
        email=None,
        new_pin=None
    ):

        data = cls.load_data()

        hashed_pin = cls.hash_pin(pin)

        for user in data:

            if (
                user["account_number"] == account_number
                and user["pin"] == hashed_pin
            ):

                if name:
                    user["name"] = name

                if age:
                    user["age"] = age

                if email:
                    user["email"] = email

                if new_pin:

                    if (
                        not str(new_pin).isdigit()
                        or len(str(new_pin)) != 4
                    ):
                        return False, "New PIN must be 4 digits"

                    user["pin"] = cls.hash_pin(new_pin)

                cls.save_data(data)

                return True, "User updated successfully"

        return False, "Invalid account number or PIN"

    @classmethod
    def delete_user(cls, account_number, pin):

        data = cls.load_data()

        hashed_pin = cls.hash_pin(pin)

        for index, user in enumerate(data):

            if (
                user["account_number"] == account_number
                and user["pin"] == hashed_pin
            ):

                data.pop(index)

                cls.save_data(data)

                return True, "Account deleted successfully"

        return False, "Invalid account number or PIN"