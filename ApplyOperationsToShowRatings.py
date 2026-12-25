from collections import deque

def apply_rating_operations(ratings):
    queue = deque()
    for i in range(len(ratings) - 1):
        if ratings[i] == ratings[i + 1]:
            ratings[i] *= 2
            ratings[i + 1] = 0
    for rating in ratings:
        if rating > 0:
            queue.append(rating)
    for rating in ratings:
        if rating == 0:
            queue.append(rating)
    return list(queue)

print(apply_rating_operations([1, 2, 2, 1, 1, 0]))
print(apply_rating_operations([0, 1]))