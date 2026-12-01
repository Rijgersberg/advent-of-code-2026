from collections import Counter
import math
from aoc import get_input


containers = [int(id) for id in get_input(day=1)]

ids = [id for id, count in Counter(containers).most_common()]

print(math.prod(ids[:3]))
print(math.prod(ids[-3:]))
