stack = []
stack.append(4)
stack.append(7)
print(stack)
top = stack[-1]
stack.append(9)
popped = stack.pop()
print(stack, popped)
print(top, len(stack))
