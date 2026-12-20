def num_equiv_species_pairs(species_pairs):
    normalized = []
    for species in species_pairs:
        normalized.append(tuple(sorted(species)))
    freq = {}
    for pair in normalized:
        freq[pair] = freq.get(pair, 0) + 1
    n = 0
    for c in freq.values():
        n += c * (c - 1) // 2
    return n

species_pairs1 = [[1,2],[2,1],[3,4],[5,6]]
species_pairs2 = [[1,2],[1,2],[1,1],[1,2],[2,2]]

print(num_equiv_species_pairs(species_pairs1))
print(num_equiv_species_pairs(species_pairs2))