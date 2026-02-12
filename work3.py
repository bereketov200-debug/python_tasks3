from collections import deque

queue = deque()

queue.append(10)
queue.append(20)
queue.append(30)

print("Очередь:", list(queue))

first = queue.popleft()
print("Первый элемент удалён:", first)
print("Очередь теперь:", list(queue))

if queue:
    print("Сейчас первый элемент:", queue[0])
