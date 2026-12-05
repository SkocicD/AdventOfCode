from press import press

buttons = open(0).read().split()
possibilities = set()
stack = [0]
while stack:
    val = stack.pop()
    possibilities.add(val)
    for button in buttons:
        result = press(val, button)
        if result not in possibilities:
            stack.append(result)

print(sum(possibilities))
