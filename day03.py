from aoc import get_input


forest = get_input(day=3)
N = len(forest)

# part 1
squares = set()
for r, row in enumerate(forest):
    for c, tree in enumerate(row):
        if tree == '#':
            for d in range(1, min(N - c, N - r)):
                if forest[r+d][c] == '#' and forest[r][c+d] == '#' and forest[r+d][c+d] == '#':
                    squares.add(((r, c), d))
print(len(squares))

# part 2
squares = set()
for r, row in enumerate(forest):
    for c, tree in enumerate(row):
        if tree == '#':
            for d in range(1, min(N - c, N - r)):
                for rot in range(-d+1, d+1):
                    r1, c1 = r+d, c-rot
                    r2, c2 = r+rot, c+d
                    r3, c3 = r+d+rot, c+d-rot
            
                    if (all(0 <= x < N for x in (r1, r2, r3, c1, c2, c3)) and 
                        forest[r1][c1] == '#' and forest[r2][c2] == '#' and forest[r3][c3] == '#'):
                        squares.add(((r, c), rot, d))                   
print(len(squares))