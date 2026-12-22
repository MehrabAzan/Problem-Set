def is_valid_itinerary(itinerary):
    itinerary = sorted(itinerary)
    lst = list(range(1, len(itinerary)))
    lst.append(lst[len(itinerary) - 2])
    return itinerary == lst

itinerary1 = [2, 1, 3]
itinerary2 = [1, 3, 3, 2]
itinerary3 = [1, 1]

print(is_valid_itinerary(itinerary1))
print(is_valid_itinerary(itinerary2))
print(is_valid_itinerary(itinerary3))