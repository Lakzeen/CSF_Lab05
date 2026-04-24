def check_balance(expr):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    
    for char in expr:
        if char in '({[':
            stack.append(char)
        elif char in ')}]':
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
    
    return len(stack) == 0

expr1 = "(a+b)*(c+d)"
expr2 = "(a+b)*(c+d"

print(f"Input: {expr1}")
print("Output: Balanced" if check_balance(expr1) else "Output: Not Balanced")

print(f"\nInput: {expr2}")
print("Output: Balanced" if check_balance(expr2) else "Output: Not Balanced")