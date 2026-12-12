import json
import random
import string
from pathlib import Path


class bank:

    database = "bank_data.json"
    data = []

    try:
        if Path(database).exists():
            with open(database, "r") as fs:
                data = json.load(fs)
        else:
            with open(database, "w") as fs:
                json.dump([], fs)
            data = []
    except:
        data = []

    @classmethod
    def __update(cls):
        with open(cls.database, "w") as fs:
            json.dump(cls.data, fs, indent=4)

    @classmethod
    def __accountnum(cls):
        alpha = random.choices(string.ascii_uppercase, k=2)
        number = random.choices(string.digits, k=10)
        special = random.choice("@#$%^&*")

        acc = alpha + number + [special]
        random.shuffle(acc)

        return "".join(acc)

    # ---------------- CREATE ACCOUNT ---------------- #

    def createaccount(self, name, age, email, pin):

        if age < 18:
            return False, "Age must be 18 or above."

        if len(str(pin)) != 4:
            return False, "PIN must contain exactly 4 digits."

        details = {
            "name": name,
            "age": age,
            "email": email,
            "pin": int(pin),
            "accountno": bank.__accountnum(),
            "balance": 0
        }

        bank.data.append(details)
        bank.__update()

        return True, details

    # ---------------- FIND USER ---------------- #

    def finduser(self, acc, pin):

        for user in bank.data:
            if user["accountno"] == acc and user["pin"] == int(pin):
                return user

        return None

    # ---------------- DEPOSIT ---------------- #

    def moneydeposit(self, acc, pin, amount):

        user = self.finduser(acc, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        if amount <= 0 or amount > 100000:
            return False, "Deposit amount should be between 1 and 100000."

        user["balance"] += amount

        bank.__update()

        return True, f"₹{amount} deposited successfully."

    # ---------------- WITHDRAW ---------------- #

    def moneywithdraw(self, acc, pin, amount):

        user = self.finduser(acc, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        if amount <= 0:
            return False, "Invalid amount."

        if amount > user["balance"]:
            return False, "Insufficient Balance."

        user["balance"] -= amount

        bank.__update()

        return True, f"₹{amount} withdrawn successfully."

    # ---------------- DETAILS ---------------- #

    def details(self, acc, pin):

        user = self.finduser(acc, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        return True, user

    # ---------------- UPDATE ---------------- #

    def updatedetails(self, acc, pin, name, email, newpin):

        user = self.finduser(acc, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        if name != "":
            user["name"] = name

        if email != "":
            user["email"] = email

        if newpin != "":

            if len(str(newpin)) != 4:
                return False, "PIN must contain 4 digits."

            user["pin"] = int(newpin)

        bank.__update()

        return True, "Account Updated Successfully."

    # ---------------- DELETE ---------------- #

    def delete(self, acc, pin):

        user = self.finduser(acc, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        bank.data.remove(user)

        bank.__update()

        return True, "Account Deleted Successfully."