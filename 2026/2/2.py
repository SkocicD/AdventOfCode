s = 'r'
r = 'roygbv'
sort = 'rvbgyo'
t = 0
for c in sorted(input(), key=sort.index):
    v = r.index(c) - r.index(s)
    t += v+6 if v <= 0 else v
    s = c
print(t)
