def most_popular_even_destination(destinations):
    freq = {}
    for destination in destinations:
        if destination % 2 == 0:
            freq[destination] = freq.get(destination, 0) + 1
    if not freq:
        return -1
    maxLst = []
    maxCount = freq[max(freq, key=freq.get)]
    for destination, amount in freq.items():
        if amount == maxCount:
            maxLst.append(destination)
    if len(maxLst) > 1:
        return min(maxLst)
    return maxLst[0]

destinations1 = [0, 1, 2, 2, 4, 4, 1]
destinations2 = [4, 4, 4, 9, 2, 4]
destinations3 = [29, 47, 21, 41, 13, 37, 25, 7]

print(most_popular_even_destination(destinations1))
print(most_popular_even_destination(destinations2))
print(most_popular_even_destination(destinations3))