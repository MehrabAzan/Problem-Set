def post_compare(draft1, draft2):
    def helper_func(draft):
        stack = []
        for c in draft:
            if c == "#":
                stack.pop()
            else:
                stack.append(c)
        return stack
    return helper_func(draft1) == helper_func(draft2)

print(post_compare("ab#c", "ad#c"))
print(post_compare("ab##", "c#d#")) 
print(post_compare("a#c", "b")) 