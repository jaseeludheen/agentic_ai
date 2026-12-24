import queue

# SSE (Server Sent Events) is a way to push events from the server to the client. In this case, we are using a queue to store events for each conversation_id. Each browser tab will have its own queue, so that when an event is published for a conversation_id, it will be sent to all the queues for that conversation_id.


subscribers = {}    # {25: [queue_1, queue_2], 26: [queue_3]} , if you go back - you are unsubscribed from the queue, if you go forward - you are subscribed to the queue



def subscribe(conversation_id):
    q = queue.Queue()   # create an empty queue for this browser tab

    if conversation_id not in subscribers:
        subscribers[conversation_id] = []    # key will be conversation_id, value will be list of queues for each browser tab

    subscribers[conversation_id].append(q)    # add the queue to the list of queues for this conversation_id
    return q    # return the queue to the caller, so they can listen for events on this queue



def unsubscribe(conversation_id, q): # either closing the tab or just coming out of the tab, so we need to remove the queue from the list of queues for this conversation_id
    if conversation_id in subscribers: # if there is someone already watching this particular conversation, 
        subscribers[conversation_id].remove(q) # remove the queue from the list of queues for this conversation_id
        if not subscribers[conversation_id]: # if the list of queues for this conversation_id is empty, then remove the key from the dictionary
            del subscribers[conversation_id]



def publish(conversation_id, event):
    if conversation_id in subscribers:
        for q in subscribers[conversation_id]:
            q.put(event)



# Sentinel value - it tells SSE stream to stop
DONE = {"type": "done"}