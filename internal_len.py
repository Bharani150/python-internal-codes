# internal code for len()
def my_len(s):
    count = 0
    for _ in s:
        count += 1
    return count


# internal code for count()
def my_count(s, sub):
    c = 0
    for i in range(len(s) - len(sub) + 1):
        if s[i:i+len(sub)] == sub:
            c += 1
    return c


# internal code for tuple()
def my_tuple(iterable):
    t = []
    for i in iterable:
        t.append(i)
    return tuple(t)


# internal code for string reversal
def reverse_string(s):
    rev = ""
    for ch in s:
        rev = ch + rev
    return rev
