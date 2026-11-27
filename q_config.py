import os

from redis import Redis
from rq import Queue

# Connect to Redis
redis_conn = Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    db=0,
    decode_responses=False
)

# Create search queue
search_queue = Queue(
    name="search",
    connection=redis_conn,
    default_timeout=900
)