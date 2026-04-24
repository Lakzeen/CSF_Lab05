queue = []

def add_customer(name):
    queue.append(name)

def serve_customer():
    if len(queue) > 0:
        served = queue.pop(0)
        print(f"Serving customer: {served}")
    else:
        print("No customers waiting")

def display_queue():
    print("Customers waiting:")
    print(queue)

add_customer("Sonam")
add_customer("Pema")
add_customer("Karma")

display_queue()
serve_customer()
print("Remaining queue:")
display_queue()