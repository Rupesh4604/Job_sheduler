import os
from celery import Celery

# Use environment variables for GCP deployment
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery_app = Celery(
    "distributed_worker",
    broker=REDIS_URL,
    backend=REDIS_URL
)

celery_app.conf.update(
    # 1. Serialization: msgpack is faster and smaller than JSON
    task_serializer='msgpack',
    result_serializer='msgpack',
    accept_content=['msgpack'],
    
    # 2. Fault Tolerance: Acknowledge tasks only AFTER execution
    task_acks_late=True,
    worker_prefetch_multiplier=1,  # Prevents one worker form hogging tasks
    
    # 3. Connection Pooling
    broker_pool_limit=None,
    
    # 4. Default Retry Policy
    task_default_retry_delay=5,  # Seconds
    task_max_retries=3,
)