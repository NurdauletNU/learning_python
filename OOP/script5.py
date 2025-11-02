# Static attributes


class User:
    user_count = 0  # Static attribute

    def __init__(self, username, email):
        self.username = username
        self.email = email
        User.user_count += 1

    def display_user(self):
        return f"Username: {self.username},  Email: {self.email}"


user1 = User("John", "johm1981@gmail.com")
user2 = User("Sally", "sally1996@gmail.com")


print(User.user_count)
print(user1.user_count)
print(user2.user_count)
