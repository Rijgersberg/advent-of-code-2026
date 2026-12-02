from aoc import get_input


world = 'roygbv'
program = get_input(day=2, as_list=False)

# part 1
dists = {}
for a in world:
    for b in world:
        p1, p2 = world.index(a), world.index(b)
        if p2 > p1:
            d = p2 - p1
        else:
            d = p2 + len(world) - p1

        dists[(a, b)] = d

print(dists)

D = 0
for s, e in zip('r' + program[:-1], 'r' + program[1:]):
    D += dists[(s, e)]
print(D)

# part 2

best_instruct = 'r'
D = dists[(best_instruct, best_instruct)]

while True:
    D += (program.count(best_instruct) -1 ) * dists[(best_instruct, best_instruct)]
    del dists[(best_instruct, best_instruct)]
    if not dists:
        break

    next_best_instruct, max_d = (None, 0)
    for (a, b), d in dists.items():
        if a == best_instruct and d > max_d:
            next_best_instruct = b
            max_d = d
    D += max_d
    
    temp_dists = dists.copy()
    for (a, b), d in dists.items():
        if best_instruct in (a, b):
            del temp_dists[(a, b)]
    dists = temp_dists

    best_instruct = next_best_instruct
    
print(D)
