def max_number_of_string_pairs(signals):
    pairs = 0
    for i in range(len(signals)):
        j = i + 1
        while j < len(signals):
            if signals[i] == "".join(reversed(signals[j])):
                pairs += 1
            j += 1
    return pairs

signals1 = ["cd", "ac", "dc", "ca", "zz"]
signals2 = ["ab", "ba", "cc"]
signals3 = ["aa", "ab"]

print(max_number_of_string_pairs(signals1))
print(max_number_of_string_pairs(signals2))
print(max_number_of_string_pairs(signals3))