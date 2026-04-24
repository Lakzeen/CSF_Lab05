queue = []

def enqueue(item):
    queue.append(item)

def dequeue():
    if len(queue) > 0:
        return queue.pop(0)
    else:
        return "Queue is empty"

def front():
    if len(queue) > 0:
        return queue[0]
    else:
        return "Queue is empty"

def is_empty():
    return len(queue) == 0

def display():
    print(queue)

enqueue(100)
enqueue(200)
enqueue(300)

print("Queue after enqueue:")
display()

print("Front element:", front())

print("Dequeued element:", dequeue())

print("Queue after dequeue:")
display()