from celery_pr1.tasks import add

result = add.delay(2, 2)
print(result)