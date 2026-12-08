def decode_string(s):
    stack = []
    cur, num = "", 0
    for ch in s:
        if ch.isdigit():
            num = num * 10 + int(ch)
        elif ch == '[':
            stack.append((cur, num))
            cur, num = "", 0
        elif ch == ']':
            last_cur, last_num = stack.pop()
            cur = last_cur + cur * last_num
        else:
            cur += ch

    return cur

print(decode_string("3[a2[c]]"))  # Output: accaccacc