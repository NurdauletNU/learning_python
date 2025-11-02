import jwt
import datetime


#JWT состоит из трёх частей:

# 1 Header (заголовок) – тип токена и алгоритм шифрования
# 2 Payload (полезные данные) – информация о пользователе
# 3 Signature (подпись) – защита данных


SECRET_KEY='mysecret'

payload = {'useer_id': 123, 'role': 'admin', 'exp': datetime.datetime.now() + datetime.timedelta(hours=1)}


token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
print(token)


# Декодирование и проверка токена

#decoded_data = jwt.decode(token, SECRET_KEY, algorithms='HS256')
#print(decoded_data)


# обработка ошибок 

try:
    decoded_data=jwt.decode(token,SECRET_KEY, algorithms='HS256')
    print(decoded_data)
except jwt.ExpiredSignatureError:
    print('Срок действия токена истек')
except jwt.InvalidTokenError:
    print('Неверный токен')