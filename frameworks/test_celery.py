from celery_tasks import add

result = add.delay(4, 5)  # Отправляем задачу в Celery
print("Task ID:", result.id)  # Выводим ID задачи
