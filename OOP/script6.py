# Static methods
# protected and private methods


class BankAccount:
    MIN_BALANCE = 100

    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if self._is_valid_amount(amount) > 0:
            self._balance += amount
            self.__log_transaction("deposit", amount)
        else:
            print("Deposit amount must be better")

    def _is_valid_amount(self, amount):  # protected method
        return amount > 0

    def __log_transaction(self, transaction_type, amount):  # private method
        print(f"Logging {transaction_type} of ${amount}. New balance ${self._balance}")

    @staticmethod  # Static method
    def is_valid_interest_rate(rate):
        return 0 <= rate <= 5


account = BankAccount("Alice", 300)
account.deposit(200)
print(BankAccount.is_valid_interest_rate(4))
