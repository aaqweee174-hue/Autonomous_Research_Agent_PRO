import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

def save_chat(user, answer):

    r.rpush("chat_history", f"User: {user}")
    r.rpush("chat_history", f"Agent: {answer}")


def get_history():

    return r.lrange("chat_history",0,-1)