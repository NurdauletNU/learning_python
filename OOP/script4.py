# getters and setters


class User:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email  # protected attribute
        self.password = password

    @property
    def email(self):
        return self._email

    # def get_email(self):
    #    return self._email

    @email.setter
    def email(self, new_email):
        if "@" in new_email:
            self._email = new_email

    # def set_email(self, new_email):
    #    if "@" in new_email:
    #        self._email = new_email


user1 = User("Anthony", "anthony@gmail.com", "qwerty123")
print(user1.email)


user1.email = "qwdqw@46"
print(user1.email)


class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, age):
        self._age = age


p = Person("Alice", 20)

p.age = 22 # setter

print(p.age)
