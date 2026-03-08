import redis
import json
from backend.config import REDIS_HOST, REDIS_PORT

redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT)

def save_session(session_id, data):

    redis_client.set(session_id, json.dumps(data))


def load_session(session_id):

    data = redis_client.get(session_id)

    if data:
        return json.loads(data)

    return {}