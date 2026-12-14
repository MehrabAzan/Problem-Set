def find_common_signals(signals1, signals2):
    answer1 = 0
    answer2 = 0
    set1 = set(signals1)
    set2 = set(signals2)
    for signal in signals1:
        if signal in set2:
            answer1 += 1
    for signal in signals2:
        if signal in set1:
            answer2 += 1
    return [answer1, answer2]

signals1_example1 = [2, 3, 2]
signals2_example1 = [1, 2]
print(find_common_signals(signals1_example1, signals2_example1))

signals1_example2 = [4, 3, 2, 3, 1]
signals2_example2 = [2, 2, 5, 2, 3, 6]
print(find_common_signals(signals1_example2, signals2_example2))

signals1_example3 = [3, 4, 2, 3]
signals2_example3 = [1, 5]
print(find_common_signals(signals1_example3, signals2_example3))