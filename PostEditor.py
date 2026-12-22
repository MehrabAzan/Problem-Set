from collections import deque

def edit_post(post):
    queue = deque()
    result = ""
    for c in post:
        if c != " ":
            queue.append(c)
        else:
            reversedWord = ""
            while queue:
                reversedWord = queue.popleft() + reversedWord
            result += reversedWord + " "
    reversedWord = ""
    while queue:
        reversedWord = queue.popleft() + reversedWord
    result += reversedWord
    return result

print(edit_post("Boost your engagement with these tips")) 
print(edit_post("Check out my latest vlog")) 