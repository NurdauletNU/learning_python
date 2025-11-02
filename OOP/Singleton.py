# Singleton
# __new__


class Database:
    __instance = None
    _initialized = False

    def __new__(cls, *args, **kwargs):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
            print("Вызов __new__")
        return cls.__instance

    def __init__(self, user, psw, port):
        if not self._initialized:  # Проверяем, была ли уже инициализация
            print("Вызов __init__")
            self.user = user
            self.psw = psw
            self.port = port
            Database._initialized = True  # Флаг предотвращает повторную инициализацию

    def __str__(self):
        return f"{self.user}, {self.psw}, {self.port}"


db1 = Database("root", 123, 80)
db2 = Database("root2", 456, 40)

print(db1.__dict__)
print(db2.__dict__)
