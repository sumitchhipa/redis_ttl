import time 
from chat_memory_ttl import add_messages, get_recent_messages 

if __name__ == "__main__":
    user_id= "saurabh" 

    add_messages(user_id, "Hi") 
    add_messages(user_id, "What is python?") 
    add_messages(user_id, "Is it product based company?") 

    print("Chat Stored in Redis....:")
    messages = get_recent_messages(user_id)
    for i in messages:
        print("-", i) 

    print("\n Waiting for time for delete....")
    time.sleep(23)

    print("\n After TTL expirey:")
    messages = get_recent_messages(user_id) 
    print(messages) 

