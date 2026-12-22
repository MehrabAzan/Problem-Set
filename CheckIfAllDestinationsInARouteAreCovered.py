def is_route_covered(trips, start_dest, end_dest):
    for dest in range(start_dest, end_dest + 1):
        covered = False
        for starti, endi in trips:
            if starti <= dest <= endi:
                covered = True
                break
        if not covered:
            return False
    return True

trips1 = [[1, 2], [3, 4], [5, 6]]
start_dest1, end_dest1 = 2, 5

trips2 = [[1, 10], [10, 20]]
start_dest2, end_dest2 = 21, 21

trips3 = [[1, 2], [3, 5]]
start_dest3, end_dest3 = 2, 5

print(is_route_covered(trips1, start_dest1, end_dest1))
print(is_route_covered(trips2, start_dest2, end_dest2))
print(is_route_covered(trips3, start_dest3, end_dest3))