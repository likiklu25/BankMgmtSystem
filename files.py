import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
accounts = {}
transactions = []
class Account:
    def __init__(self, acc_no, name, acc_type, balance):
        self.acc_no = acc_no
        self.name = name
        self.acc_type = acc_type
        self.balance = balance
        self.created_on = datetime.now()
        self.status = "Active"
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            return True
        return False
class Transaction:
    def __init__(self, txn_id, acc_no, txn_type, amount):
        self.txn_id = txn_id
        self.acc_no = acc_no
        self.txn_type = txn_type
        self.amount = amount
        self.time = datetime.now()
    def to_list(self):
        return [self.txn_id, self.acc_no, self.txn_type, self.amount, self.time]
def save_accounts():
    data = []
    for acc in accounts.values():
        data.append([acc.acc_no, acc.name, acc.acc_type, acc.balance])
    pd.DataFrame(data, columns=["AccNo","Name","Type","Balance"]).to_csv("accounts.csv", index=False)
def load_accounts():
    try:
        df = pd.read_csv("accounts.csv")
        for _, row in df.iterrows():
            accounts[int(row["AccNo"])] = Account(row["AccNo"], row["Name"], row["Type"], row["Balance"])
    except:
        pass
def save_transactions():
    df = pd.DataFrame([t.to_list() for t in transactions],
                      columns=["TxnID","AccNo","Type","Amount","Time"])
    df.to_csv("transactions.csv", index=False)
def create_account():
    acc_no = int(input("Acc No: "))
    if acc_no in accounts:
        print("Account already exists!")
        return
    name = input("Name: ")
    acc_type = input("Type (Savings/Current): ")
    balance = float(input("Balance: "))
    accounts[acc_no] = Account(acc_no, name, acc_type, balance)
    print("Account created!")
def deposit():
    acc_no = int(input("Acc No: "))
    amt = float(input("Amount: "))
    if acc_no in accounts:
        accounts[acc_no].deposit(amt)
        transactions.append(Transaction(len(transactions)+1, acc_no, "Deposit", amt))
        print("Deposit successful")
    else:
        print("Account not found")
def withdraw():
    acc_no = int(input("Acc No: "))
    amt = float(input("Amount: "))
    if acc_no in accounts and accounts[acc_no].withdraw(amt):
        transactions.append(Transaction(len(transactions)+1, acc_no, "Withdraw", amt))
        print("Withdraw successful")
    else:
        print("Insufficient balance / Account not found")
def transfer():
    from_acc = int(input("From Acc: "))
    to_acc = int(input("To Acc: "))
    amt = float(input("Amount: "))
    if from_acc in accounts and to_acc in accounts:
        if accounts[from_acc].withdraw(amt):
            accounts[to_acc].deposit(amt)
            transactions.append(Transaction(len(transactions)+1, from_acc, "Transfer", amt))
            print("Transfer successful")
        else:
            print("Insufficient balance")
    else:
        print("Invalid accounts")


def view_accounts():
    for acc in accounts.values():
        print(acc.acc_no, acc.name, acc.acc_type, acc.balance)


def stats():
    balances = np.array([acc.balance for acc in accounts.values()])
    if len(balances) == 0:
        print("No data")
        return
    print("Total:", np.sum(balances))
    print("Average:", np.mean(balances))
    print("Max:", np.max(balances))
    print("Min:", np.min(balances))


def show_charts():
    names = [acc.name for acc in accounts.values()]
    balances = [acc.balance for acc in accounts.values()]
    if not names:
        print("No data")
        return
    plt.bar(names, balances)
    plt.title("Balances")
    plt.show()
    plt.pie(balances, labels=names, autopct="%1.1f%%")
    plt.show()


def main():
    load_accounts()
    while True:
        print("\n===== SBMS MENU =====")
        print("1.Create Account")
        print("2.Deposit")
        print("3.Withdraw")
        print("4.Transfer")
        print("5.View Accounts")
        print("6.Statistics")
        print("7.Charts")
        print("8.Save")
        print("9.Exit")
        ch = input("Choice: ")
        if ch == "1":
            create_account()
        elif ch == "2":
            deposit()
        elif ch == "3":
            withdraw()
        elif ch == "4":
            transfer()
        elif ch == "5":
            view_accounts()
        elif ch == "6":
            stats()
        elif ch == "7":
            show_charts()
        elif ch == "8":
            save_accounts()
        elif ch == "9":
            print("Thank you!")
            break
        else:
            print("Invalid choice")
if __name__ == "__main__":
    main()


