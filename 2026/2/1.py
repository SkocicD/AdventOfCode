s = 'r'
r = 'roygbv'
t = 0
for c in input():
    v = r.index(c) - r.index(s)
    t += v+6 if v <= 0 else v
    s = c
print(t)
