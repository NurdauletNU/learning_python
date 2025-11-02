# Encalsulation


class BadBankAccount:
    def __init__(self, balance):
        self.balance = balance  # Здесь создается публичный атрибут balance, доступ к которому можно получить напрямую


account = BadBankAccount(0.0)
account.balance = -1

# print(account.balance)


class BankAccount:
    def __init__(self):
        self._balance = 0.0

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount


account1 = BankAccount()


print(account1.balance)

account1.deposit(2.5)
account1.withdraw(2.2)
print(account1.balance)
