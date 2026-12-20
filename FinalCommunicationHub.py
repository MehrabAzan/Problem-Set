def find_final_hub(paths):
    lstHubA = []
    lstHubB = []
    for hubA, hubB in paths:
        lstHubA.append(hubA)
        lstHubB.append(hubB)
    for hubB in lstHubB:
        if hubB not in lstHubA:
            return hubB

paths1 = [["Earth", "Mars"], ["Mars", "Titan"], ["Titan", "Europa"]]
paths2 = [["Alpha", "Beta"], ["Gamma", "Alpha"], ["Beta", "Delta"]]
paths3 = [["StationA", "StationZ"]]

print(find_final_hub(paths1)) 
print(find_final_hub(paths2)) 
print(find_final_hub(paths3))