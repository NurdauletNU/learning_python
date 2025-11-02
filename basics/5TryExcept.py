# try-except используется для обработки исключений (ошибок), чтобы программа не завершалась аварийно.





try:
    a = int(input())
    b = int(input())
    if b==0:
        raise ZeroDivisionError("Ошибка, Деление на ноль невозможно!")
    res = a/b
    if res<1:
        raise ArithmeticError("Значение меньше единицы")
    print(res)
except Exception as e:
    print(e)
    
