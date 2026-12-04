from app.celery_app import celery_app


@celery_app.task
def notify_document(title):
    message = f"New veterinary document added: {title}"
    print(message)

    return message