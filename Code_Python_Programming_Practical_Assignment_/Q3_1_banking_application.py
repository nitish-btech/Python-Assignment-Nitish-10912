# Name: Nitish Kumar
# Roll Number: 10912
# Unit: 3
# Question Number: 3.1

"""
Multi-Account Banking Application
Demonstrates:
Classes, Objects, Inheritance, Encapsulation,
Polymorphism and Custom Exceptions.
"""

from datetime import datetime


# Custom Exceptions
class BankError(Exception):
    pass


class InsufficientFundsError(BankError):
    pass


class InvalidAmountError(BankError):
    pass


class AccountNotFoundError(BankError):
    pass


# Account Base Class
class Account:
    bank_name = "Python National Bank"
    total_accounts = 0

    def __init__(self, account_number, holder_name, opening_balance=0.0):
        if opening_balance < 0:
            raise InvalidAmountError("Opening balance cannot be negative")

        self.account_number = account_number
        self.holder_name = holder_name
        self.__balance = float(opening_balance)
        self.transactions = []

        Account.total_accounts += 1
        self._record("OPEN", opening_balance)

    @property
    def balance(self):
        return self.__balance

    def _set_balance(self, new_balance):
        self.__balance = new_balance

    def _record(self, kind, amount):
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append(
            (time, kind, amount, self.__balance)
        )

    @staticmethod
    def validate_amount(amount):
        if not isinstance(amount, (int, float)) or amount <= 0:
            raise InvalidAmountError("Amount must be a positive number")

    def deposit(self, amount):
        self.validate_amount(amount)
        self.__balance += amount
        self._record("DEPOSIT", amount)

    def withdraw(self, amount):
        self.validate_amount(amount)

        if amount > self.__balance:
            raise InsufficientFundsError(
                f"Insufficient funds. Balance Rs.{self.__balance:.2f}"
            )

        self.__balance -= amount
        self._record("WITHDRAW", amount)

    def monthly_update(self):
        return 0.0

    def account_type(self):
        return "Basic"

    def statement(self):
        print(f"\n--- Statement: {self.account_number} ({self.holder_name}) ---")
        print(f"{'Date/Time':<21}{'Type':<14}{'Amount':>10}{'Balance':>12}")

        for time, kind, amount, balance in self.transactions:
            print(
                f"{time:<21}{kind:<14}{amount:>10.2f}{balance:>12.2f}"
            )

    def __str__(self):
        return (
            f"{self.account_number:<8}{self.holder_name:<15}"
            f"{self.account_type():<10}Rs.{self.balance:>10.2f}"
        )


# Savings Account
class SavingsAccount(Account):
    INTEREST_RATE = 4.0
    MIN_BALANCE = 500.0

    def account_type(self):
        return "Savings"

    def withdraw(self, amount):
        self.validate_amount(amount)

        if self.balance - amount < self.MIN_BALANCE:
            raise InsufficientFundsError(
                f"Savings accounts must keep a minimum balance "
                f"of Rs.{self.MIN_BALANCE:.2f}"
            )

        super().withdraw(amount)

    def monthly_update(self):
        interest = self.balance * self.INTEREST_RATE / 100 / 12

        if interest > 0:
            self._set_balance(self.balance + interest)
            self._record("INTEREST", interest)

        return interest


# Current Account
class CurrentAccount(Account):
    OVERDRAFT_LIMIT = 5000.0
    MONTHLY_FEE = 100.0

    def account_type(self):
        return "Current"

    def withdraw(self, amount):
        self.validate_amount(amount)

        if self.balance - amount < -self.OVERDRAFT_LIMIT:
            raise InsufficientFundsError(
                f"Overdraft limit of Rs.{self.OVERDRAFT_LIMIT:.2f} exceeded"
            )

        self._set_balance(self.balance - amount)
        self._record("WITHDRAW", amount)

    def monthly_update(self):
        self._set_balance(self.balance - self.MONTHLY_FEE)
        self._record("FEE", self.MONTHLY_FEE)
        return -self.MONTHLY_FEE


# Bank Class
class Bank:
    def __init__(self):
        self.accounts = {}
        self.next_number = 1001

    def open_account(self, kind, holder_name, opening_balance):
        number = f"AC{self.next_number}"

        if kind == "savings":
            if opening_balance < SavingsAccount.MIN_BALANCE:
                raise InvalidAmountError(
                    f"Savings needs at least Rs.{SavingsAccount.MIN_BALANCE:.0f} to open"
                )
            account = SavingsAccount(number, holder_name, opening_balance)

        elif kind == "current":
            account = CurrentAccount(number, holder_name, opening_balance)

        else:
            raise BankError("Unknown account type")

        self.accounts[number] = account
        self.next_number += 1
        return account

    def find(self, number):
        number = number.strip().upper()

        if number not in self.accounts:
            raise AccountNotFoundError(f"Account {number} not found")

        return self.accounts[number]

    def transfer(self, from_number, to_number, amount):
        if from_number.strip().upper() == to_number.strip().upper():
            raise BankError("Cannot transfer to the same account")

        source = self.find(from_number)
        target = self.find(to_number)

        source.withdraw(amount)
        target.deposit(amount)

        return source, target

    def run_month_end(self):
        print("\nMonth-end processing:")

        for account in self.accounts.values():
            change = account.monthly_update()
            print(
                f" {account.account_number}: change Rs.{change:+.2f}"
            )

    def list_accounts(self):
        if not self.accounts:
            print("No accounts yet.")
            return

        print(f"\n{'A/C No':<8}{'Holder':<15}{'Type':<10}{'Balance':>13}")
        print("-" * 46)

        for account in self.accounts.values():
            print(account)

        total = sum(a.balance for a in self.accounts.values())

        print("-" * 46)
        print(
            f"Total deposits in {Account.bank_name}: Rs.{total:.2f}"
        )


# Menu Helpers
def read_amount(message):
    text = input(message).strip()

    try:
        return float(text)
    except ValueError:
        raise InvalidAmountError(f"'{text}' is not a valid amount")


# Main Function
def main():
    bank = Bank()

    # Demo Accounts
    bank.open_account("savings", "Aarav Sharma", 10000)
    bank.open_account("current", "Diya Verma", 25000)
    bank.open_account("savings", "Rohan Das", 2500)

    print("=" * 50)
    print(f" {Account.bank_name.upper()}")
    print(" Nitish Kumar | Roll No. 10912")
    print("=" * 50)

    while True:
        print("\n===== MENU =====")
        print("1. Open new account      2. Deposit        3. Withdraw")
        print("4. Transfer money        5. Check balance 6. Account statement")
        print("7. List all accounts     8. Month-end update")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                name = input("Holder name: ").strip()

                if not name:
                    raise BankError("Name cannot be empty")

                kind = input(
                    "Account type (savings/current): "
                ).strip().lower()

                amount = read_amount("Opening balance: ")
                account = bank.open_account(kind, name, amount)

                print(
                    f"Account created! Number: {account.account_number}"
                )

            elif choice == "2":
                account = bank.find(input("Account number: "))
                account.deposit(read_amount("Deposit amount: "))

                print(
                    f"Deposited. New balance: Rs.{account.balance:.2f}"
                )

            elif choice == "3":
                account = bank.find(input("Account number: "))
                account.withdraw(read_amount("Withdraw amount: "))

                print(
                    f"Withdrawn. New balance: Rs.{account.balance:.2f}"
                )

            elif choice == "4":
                source = input("From account: ")
                target = input("To account : ")
                amount = read_amount("Amount: ")

                a, b = bank.transfer(source, target, amount)

                print(
                    f"Transferred Rs.{amount:.2f} "
                    f"from {a.account_number} to {b.account_number}"
                )

            elif choice == "5":
                account = bank.find(input("Account number: "))

                print(
                    f"Balance of {account.holder_name}: "
                    f"Rs.{account.balance:.2f}"
                )

            elif choice == "6":
                bank.find(input("Account number: ")).statement()

            elif choice == "7":
                bank.list_accounts()

            elif choice == "8":
                bank.run_month_end()

            elif choice == "0":
                print("Thank you for banking with us!")
                break

            else:
                print("Invalid choice! Try again.")

        except BankError as error:
            print("Banking error:", error)


if __name__ == "__main__":
    main()