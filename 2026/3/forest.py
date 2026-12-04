class forest:
    TREE = '#'
    GROUND = '.'

    def __init__(self, inp):
        self.grid = list(map(list, inp.split()))
        self.size = len(self.grid)
        self.curr = (0, 0)

    def get_square(self, top, side_length, rot=0):
        sq = [top,
              (top[0] + rot, top[1]+side_length - rot),
              (top[0]+side_length, top[1]+side_length-2*rot),
              (top[0] + side_length - rot, top[1]-rot)]
        return sq if self.contains(sq) else []

    def next(self):
        ret = self.curr
        if self.curr == (self.size-1, self.size-1):
            self.curr = None
        elif self.curr[1] < self.size - 1:
            self.curr = (self.curr[0], self.curr[1]+1)
        else:
            self.curr = (self.curr[0]+1, 0)

        return ret

    def available(self):
        return self.curr is not None

    def contains(self, loc):
        if isinstance(loc, list):
            return all([self.contains(l) for l in loc])
        else:
            return loc[0] < self.size and loc[0] >= 0 and loc[1] < self.size and loc[1] >= 0

    def is_tree(self, loc):
        if isinstance(loc, list):
            return loc and all([self.is_tree(l) for l in loc])
        else:
            return self.grid[loc[0]][loc[1]] == self.TREE
