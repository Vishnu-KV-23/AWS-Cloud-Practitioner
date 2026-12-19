from collections import deque
kitchen, loyalty = deque(), deque()
for queue in (kitchen, loyalty):
    queue.append("order-17")
print(kitchen.popleft())
print(loyalty.popleft())
