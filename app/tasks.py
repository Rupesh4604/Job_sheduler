from .celery_config import celery_app
import time
import random

@celery_app.task(bind=True, name="process_data_task")
def process_data(self, payload: dict):
    try:
        # Simulate processing
        time.sleep(random.uniform(0.1, 0.5)) 
        
        # Chaos Engineering: Simulate random failure to test retries
        if random.random() < 0.05:
            raise ValueError("Random simulation error")
            
        return {"status": "success", "processed_id": payload.get("id")}
        
    except Exception as exc:
        # Automatic Retry with Exponential Backoff
        # 2s, 4s, 8s...
        raise self.retry(exc=exc, countdown=2 ** self.request.retries)