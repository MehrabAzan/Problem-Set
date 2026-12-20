def navigate_research_station(station_layout, observations):
    dictionary = {}
    for i, point in enumerate(station_layout):
        dictionary[point] = i
    result = 0
    previousIdx = 0
    for c in observations:
        currIdx = dictionary[c]
        distance = abs(currIdx - previousIdx)
        previousIdx = currIdx
        result += distance
    return result

station_layout1 = "pqrstuvwxyzabcdefghijklmno"
observations1 = "wildlife"

station_layout2 = "abcdefghijklmnopqrstuvwxyz"
observations2 = "cba"

print(navigate_research_station(station_layout1, observations1))  
print(navigate_research_station(station_layout2, observations2))