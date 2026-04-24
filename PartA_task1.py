stack = []

def push(item):
    stack.append(item)

def pop():
    if len(stack) > 0:
        return stack.pop()
    else:
        return "Stack is empty"

def peek():
    if len(stack) > 0:
        return stack[-1]
    else:
        return "Stack is empty"

def is_empty():
    return len(stack) == 0

def display():
    print(stack)

push(10)
push(20)
push(30)

print("Stack after pushing elements:")
display()

print("Top element:", peek())

print("Popped element:", pop())

print("Stack after popping:")
display()