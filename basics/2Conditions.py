age = 20

if age > 18:
    print("You can come in")
elif age > 65:
    print("You are a pensioner")
else:
    print("You don't have to come in")


# тернарный оператор

fruit = "mango"

res = "OK" if fruit is "mango" else "error"
print(res)


# match-case

status = 404

match status:
    case 200:
        print("Ok")
    case 404:
        print("not found")
    case 500:
        print("server error")
    case _:
        print("Unknown Status")
