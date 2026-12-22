def clean_post(post):
    stack = []
    for c in post:
        if stack:
            if stack[-1].lower() == c.lower():
                stack.pop()
            else:
                stack.append(c)
        else:
            stack.append(c)
    s = ""
    for c in stack:
        s += c
    return s

print(clean_post("poOost")) 
print(clean_post("abBAcC")) 
print(clean_post("s")) 