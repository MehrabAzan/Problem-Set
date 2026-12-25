def min_remaining_watchlist(watchlist):
    stack = []
    for c in watchlist:
        if stack and stack[-1] == 'A' and c == 'B':
            stack.pop()
        elif stack and stack[-1] == 'C' and c == 'D':
            stack.pop()
        else:
            stack.append(c)
    return len(stack)

print(min_remaining_watchlist("ABFCACDB")) 
print(min_remaining_watchlist("ACBBD"))