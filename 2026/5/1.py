# every step should return an int, some steps will convert to str in the middle
# there will be 10^3 inputs (3 spaces with 10 options (9 in input plus do nothing)
def calc(recipe):
    tot = 0
    for step in recipe:
        print(step, tot)
        # multiplication
        if '*' in step:
            tot *= int(step[2])
        # division
        if '/' in step:
            tot = int(tot/int(step[2]))
        # octal
        elif 'o' in step:
            tot = int(oct(tot)[2:])
        # char convert
        elif '>' in step:
            tot = int(str(tot).replace(step[1], step[4]))
        # backspace
        elif 'b' in step:
            tot = int(str(tot)[:-1] if tot > 10 else 0)
        # simple append
        elif step[1].isnumeric():
            tot = int(str(tot)+step[1])
    return tot


buttons = open(0).read().split()
possibilities = set()
for b1 in buttons:
    recipe = [b1]
    possibilities.add(calc(recipe))
    for b2 in buttons:
        recipe.append(b2)
        possibilities.add(calc(recipe))
        for b3 in buttons:
            recipe.append(b3)
            possibilities.add(calc(recipe))
            recipe.pop(-1)
        recipe.pop(-1)


print(sum(possibilities))
