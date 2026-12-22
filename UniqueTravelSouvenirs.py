def unique_souvenir_counts(souvenirs):
    freq = {}
    for souvenir in souvenirs:
        freq[souvenir] = freq.get(souvenir, 0) + 1
    for n in freq.values():
        if n > 1:
            return True
    return False

souvenirs1 = ["keychain", "hat", "hat", "keychain", "keychain", "postcard"]
souvenirs2 = ["postcard", "postcard", "postcard", "postcard"]
souvenirs3 = ["keychain", "magnet", "hat", "candy", "postcard", "stuffed bear"]

print(unique_souvenir_counts(souvenirs1))  
print(unique_souvenir_counts(souvenirs2)) 
print(unique_souvenir_counts(souvenirs3))