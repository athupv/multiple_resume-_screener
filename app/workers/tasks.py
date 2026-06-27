from app.workers.celery_app import celery_app
from app.api.routes.screening import process_screening_batch_bg

@celery_app.task(name="app.workers.tasks.screen_batch_task")
def screen_batch_task(batch_id: int, jd_id: int):
    """
    Celery task wrapper to screen a batch in a distributed architecture.
    """
    process_screening_batch_bg(batch_id, jd_id)
