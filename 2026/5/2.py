def apply(val, step):
    # multiplication
    if '*' in step:
        next = val * int(step[2])
    # division
    if '/' in step:
        next = int(val/int(step[2]))
    # octal
    elif 'o' in step:
        next = int(oct(val)[2:])
    # char convert
    elif '>' in step:
        next = int(str(val).replace(step[1], step[4]))
    # backspace
    elif 'b' in step:
        next = int(str(val)[:-1] if val > 10 else 0)
    # simple append
    elif step[1].isnumeric():
        next = int(str(val)+step[1])
    return next if len(str(next)) < 5 else val


buttons = open(0).read().split()
possibilities = set()
stack = [0]
while stack:
    val = stack.pop()
    possibilities.add(val)
    for button in buttons:
        ret = apply(val, button)
        if ret not in possibilities:
            stack.append(ret)

print(sum(possibilities))
