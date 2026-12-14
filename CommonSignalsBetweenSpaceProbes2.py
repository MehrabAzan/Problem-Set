def find_common_signals(signals1, signals2):
    answer1 = 0
    answer2 = 0
    freqMap1 = {}
    freqMap2 = {}
    for signal in signals1:
        freqMap1[signal] = freqMap1.get(signal, 0) + 1
    for signal in signals2:
        freqMap2[signal] = freqMap2.get(signal, 0) + 1
    for signal in signals1:
        if signal in freqMap2:
            answer2 += freqMap2.pop(signal)
    for signal in signals2:
        if signal in freqMap1:
            answer1 += freqMap1.pop(signal)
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

# Sets is the better solution as it is a lot more simplier to implement