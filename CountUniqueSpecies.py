def count_unique_species(ecosystem_data):
    cleaned = ""
    for c in ecosystem_data:
        if c.isalpha():
            cleaned += " "
        else:
            cleaned += c
    cleaned = cleaned.split()
    unique = set()
    for item in cleaned:
        unique.add(int(item))
    return len(unique)

ecosystem_data1 = "f123de34g8hi34"
ecosystem_data2 = "species1234forest234"
ecosystem_data3 = "x1y01z001"

print(count_unique_species(ecosystem_data1))
print(count_unique_species(ecosystem_data2))
print(count_unique_species(ecosystem_data3))