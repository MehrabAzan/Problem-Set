def remove_duplicate_shows(schedule):
    stack = []
    for c in schedule:
        if stack and stack[-1] == c:
            stack.pop()
        elif stack and stack[-1] != c:
            stack.append(c)
        elif not stack:
            stack.append(c)
    return "".join(stack)

print(remove_duplicate_shows("abbaca")) 
print(remove_duplicate_shows("azxxzy"))