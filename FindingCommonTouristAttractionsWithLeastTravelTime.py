def find_attractions(tourist_list1, tourist_list2):
    dictionary = {}
    for i in range(len(tourist_list1)):
        for j in range(len(tourist_list2)):
            if tourist_list1[i] == tourist_list2[j]:
                dictionary[tourist_list1[i]] = i + j
    result = []
    mininimum = min(dictionary.values())
    for attraction, travelTime in dictionary.items():
        if travelTime == mininimum:
            result.append(attraction)
    return result

tourist_list1 = ["Eiffel Tower","Louvre Museum","Notre-Dame","Disneyland"]
tourist_list2 = ["Colosseum","Trevi Fountain","Pantheon","Eiffel Tower"]

print(find_attractions(tourist_list1, tourist_list2))

tourist_list1 = ["Eiffel Tower","Louvre Museum","Notre-Dame","Disneyland"]
tourist_list2 = ["Disneyland","Eiffel Tower","Notre-Dame"]

print(find_attractions(tourist_list1, tourist_list2))

tourist_list1 = ["beach","mountain","forest"]
tourist_list2 = ["mountain","beach","forest"]

print(find_attractions(tourist_list1, tourist_list2))