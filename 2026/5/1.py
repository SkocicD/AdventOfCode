from press import press

buttons = open(0).read().split()
possibilities = set()
for b1 in buttons:
    val1 = press(0, b1)
    possibilities.add(val1)
    for b2 in buttons:
        val2 = press(val1, b2)
        possibilities.add(val2)
        for b3 in buttons:
            val3 = press(val2, b3)
            possibilities.add(val3)

print(sum(possibilities))
