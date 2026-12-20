def distinct_averages(species_populations):
    distinctAvg = set()
    while species_populations:
        maxN = max(species_populations)
        minN = min(species_populations)
        species_populations.remove(maxN)
        species_populations.remove(minN)
        distinctAvg.add((maxN+minN)/2)
    return len(distinctAvg)

species_populations1 = [4,1,4,0,3,5]
species_populations2 = [1,100]

print(distinct_averages(species_populations1))
print(distinct_averages(species_populations2))