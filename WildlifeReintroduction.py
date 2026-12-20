def max_species_copies(raised_species, target_species):
    freqMap = {}
    for species in target_species:
        freqMap[species] = 0
    for species in raised_species:
        if species in freqMap:
            freqMap[species] += 1
    return min(freqMap.values())

raised_species1 = "abcba"
target_species1 = "abc"
print(max_species_copies(raised_species1, target_species1))  # Output: 1

raised_species2 = "aaaaabbbbcc"
target_species2 = "abc"
print(max_species_copies(raised_species2, target_species2)) # Output: 2