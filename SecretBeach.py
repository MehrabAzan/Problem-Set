import string

def decode_message(key, message):
    key = key.replace(" ", "")
    seen = set()
    uniqueKey = []
    for c in key:
        if c not in seen:
            seen.add(c)
            uniqueKey.append(c)
    dictionary = {}
    for encoded, decoded in zip(uniqueKey, string.ascii_lowercase):
        dictionary[encoded] = decoded
    s = ""
    for c in message:
        if c == " ":
            s += " "
        else:
            s += dictionary[c]
    return s

key1 = "the quick brown fox jumps over the lazy dog"
message1 = "vkbs bs t suepuv"

print(decode_message(key1, message1))

key2 = "eljuxhpwnyrdgtqkviszcfmabo"
message2 = "hntu depcte lxejw lxwntu zwx piqfx"

print(decode_message(key2, message2))