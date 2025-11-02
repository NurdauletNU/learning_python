#Redis (Remote Dictionary Server) — это сверхбыстрая NoSQL база данных (всё хранится в памяти RAM).
#Применяется для:
#✅ Кэширования данных (например, ускорение API)
#✅ Очередей задач (например, с Celery)
#✅ Счётчиков (онлайн-пользователи, просмотры)
#✅ Pub/Sub (уведомления, чаты)

#Redis работает по принципу "ключ-значение", где ключи — строки, а значения — разные типы данных.



import redis

redis_client = redis.Redis(host='localhost', port=6379, db=0)

redis_client.set('mykey', 'Hello Python!')


value = redis_client.get('mykey')
print(value.decode())
redis_client.hset("user:1", mapping={"name": "Alice", "age": 25})
print(redis_client.hgetall("user:1"))



