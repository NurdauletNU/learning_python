# Accessing and modifying object data
# The traditional way: make the data private and use getters and setters;


class User:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email  # protected attribute
        self.__password = password  # private attribute

    def say_hi_to_user(self, user):
        print(
            f"Sending message to {user.username}: Hi {user.username} it's  {self.username} "
        )

    def get_email(self):
        return self._email


user1 = User("dantheman", "dan@gmail.com", "123")
user2 = User("batman", "bat@outlook.com", "abc")

user1.say_hi_to_user(user2)

print(user1.username)

user1.username = "danny"

print(user1.username)

print(user1._email)  # it' s working however not recommended


print(user1._User__password)  # it's working but don't do it anyway
