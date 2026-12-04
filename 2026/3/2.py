from forest import forest

forst = forest(open(0).read())
tot = 0
while forst.available():
    pos = forst.next()
    if forst.is_tree(pos):
        for side_length in range(1, forst.size - pos[0]):
            for rotation in range(side_length):
                sq = forst.get_square(pos, side_length, rotation)
                if forst.is_tree(sq):
                    tot += 1
print(tot)
