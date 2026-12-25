def make_smallest_watchlist(watchlist):
    lst = list(watchlist)
    left_pointer = 0
    right_pointer = len(watchlist) - 1
    while left_pointer < right_pointer:
        if lst[left_pointer] != lst[right_pointer]:
            if lst[left_pointer] > lst[right_pointer]:
                lst[left_pointer] = lst[right_pointer]
            elif lst[right_pointer] > lst[left_pointer]:
                lst[right_pointer] = lst[left_pointer]
        left_pointer += 1
        right_pointer -= 1
    s = "".join(lst)
    return s

print(make_smallest_watchlist("egcfe"))
print(make_smallest_watchlist("abcd"))
print(make_smallest_watchlist("seven"))