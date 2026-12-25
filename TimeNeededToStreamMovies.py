from collections import deque

def time_required_to_stream(movies, k):
    time = 0
    queue = deque()
    for i in range(len(movies)):
        queue.append((i, movies[i]))
    while queue:
        i, movie = queue.popleft()
        movie -= 1
        time += 1
        if i == k and movie == 0:
            return time
        if movie > 0:
            queue.append((i, movie))

print(time_required_to_stream([2, 3, 2], 2)) 
print(time_required_to_stream([5, 1, 1, 1], 0))