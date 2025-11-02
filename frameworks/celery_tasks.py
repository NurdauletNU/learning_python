#Celery — это асинхронный менеджер задач, который позволяет выполнять фоновую обработку данных.
#Redis выступает брокером сообщений (очередью задач), куда Celery отправляет задания, а воркеры (workers) их выполняют.

#📌 Где используется?
#✅ Обработка изображений / видео
#✅ Отправка email, SMS, уведомлений
#✅ Фоновый анализ данных
#✅ Запуск тяжёлых вычислений без блокировки API

from celery import Celery

# Настройки Celery (указываем Redis как брокер)
celery_app = Celery("tasks", broker="redis://localhost:6379/0")

@celery_app.task
def add(x, y):
    return x + y

# Открываем новый терминал WSL и запускаем воркера:
# celery -A celery_tasks worker --loglevel=info

