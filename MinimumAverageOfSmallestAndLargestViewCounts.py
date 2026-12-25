def minimum_average_view_count(view_counts):
    average_views = []
    while view_counts:
        min_view_count = float("inf")
        max_view_count = 0
        left_pointer = 0
        right_pointer = len(view_counts) - 1
        while left_pointer < right_pointer:
            if view_counts[left_pointer] < min_view_count:
                min_view_count = view_counts[left_pointer]
            if view_counts[right_pointer] < min_view_count:
                min_view_count = view_counts[right_pointer]
            if view_counts[left_pointer] > max_view_count:
                max_view_count = view_counts[left_pointer]
            if view_counts[right_pointer] > max_view_count:
                max_view_count = view_counts[right_pointer]
            left_pointer += 1
            right_pointer -= 1
        average_views.append((min_view_count + max_view_count) / 2)
        view_counts.remove(max_view_count)
        view_counts.remove(min_view_count)
    return min(average_views)

print(minimum_average_view_count([7, 8, 3, 4, 15, 13, 4, 1])) 
print(minimum_average_view_count([1, 9, 8, 3, 10, 5])) 
print(minimum_average_view_count([1, 2, 3, 7, 8, 9])) 