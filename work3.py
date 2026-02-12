stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print("Стек:", stack)

top = stack.pop()
print("Верхний элемент удалён:", top)
print("Стек теперь:", stack)

if stack:
    print("Сейчас верхний элемент:", stack[-1])
