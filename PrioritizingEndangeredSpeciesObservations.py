def prioritize_observations(observed_species, priority_species):
    priorityLst = []
    remaining = []
    for species in observed_species:
        if species in priority_species:
            remaining.append(species)
        else:
            priorityLst.append(species)
    result = sorted(remaining, key=lambda x: priority_species.index(x))
    result.extend(sorted(priorityLst))
    return result

observed_species1 = ["🐯", "🦁", "🦌", "🦁", "🐯", "🐘", "🐍", "🦑", "🐻", "🐯", "🐼"]
priority_species1 = ["🐯", "🦌", "🐘", "🦁"]  

observed_species2 = ["bluejay", "sparrow", "cardinal", "robin", "crow"]
priority_species2 = ["cardinal", "sparrow", "bluejay"]

print(prioritize_observations(observed_species1, priority_species1))
print(prioritize_observations(observed_species2, priority_species2)) 