from collections import Counter
from math import prod

c = dict(Counter(list(map(int, open(0).read().split()))))
print(prod(sorted(c, key=c.get, reverse=True)[:3]))
