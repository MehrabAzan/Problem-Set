def remove_low_rated_destinations(destinations, rating_threshold):
    result = {}
    for city, rating in destinations.items():
        if rating_threshold < rating:
            result[city] = rating
    return result

destinations = {"Paris": 4.8, "Berlin": 3.5, "Addis Ababa": 4.9, "Moscow": 2.8}
destinations2 = {"Bogotá": 4.8, "Kansas City": 3.9, "Tokyo": 4.5, "Sydney": 3.0}

print(remove_low_rated_destinations(destinations, 4.0))
print(remove_low_rated_destinations(destinations2, 4.9))