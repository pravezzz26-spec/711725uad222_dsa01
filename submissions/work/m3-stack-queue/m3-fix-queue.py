from collections import deque

queue = deque(["Meena", "Ravi", "Asha"])
while queue:
    student = queue.pop()
    print("Serving", student)
