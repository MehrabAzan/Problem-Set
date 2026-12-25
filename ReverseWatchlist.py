def reverse_watchlist(watchlist):
    left_pointer = 0
    right_pointer = len(watchlist) - 1
    while left_pointer < right_pointer:
        temp = watchlist[left_pointer]
        watchlist[left_pointer] = watchlist[right_pointer]
        watchlist[right_pointer] = temp
        left_pointer += 1
        right_pointer -= 1
    return watchlist

watchlist = ["Breaking Bad", "Stranger Things", "The Crown", "The Witcher"]

print(reverse_watchlist(watchlist))