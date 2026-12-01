from collections import deque

# Initialize an empty deque
queue = deque([])

# Add elements to the right end (standard enqueue)
queue.append(10)
queue.append(20)
queue.append(30)
queue.append(40)

# Add an element to the left end (front of the queue)
queue.appendleft(5)

print(queue)
# Output: deque([5, 10, 20, 30, 40])