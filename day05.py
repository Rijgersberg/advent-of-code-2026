import itertools
import re
import sys

from aoc import get_input


sys.setrecursionlimit(100_000)

buttons = list(get_input(day=5, as_list=False).split())

def press(display, button):
    output = None
    if m := re.fullmatch(r'\[(\d)\]', button):
        digit = m.group(1)
        output = display + digit if display != '0' else digit
    elif m := re.fullmatch(r'\[\*(\d)\]', button):
        digit = m.group(1)
        output = str(int(display) * int(digit))
    elif m := re.fullmatch(r'\[/(\d)\]', button):
        digit = m.group(1)
        output = str(int(display) // int(digit))
    elif m := re.fullmatch(r'\[(\d)->(\d)]', button):
        d1 = m.group(1)
        d2 = m.group(2)
        output = display.replace(d1, d2)
    elif button == '[oct]':
        output = oct(int(display))[2:]
    elif button == '[bksp]':
        output = display[:-1]
    else:
        print(button, display)
        raise ValueError()

    if not output:
        output = '0'

    return output if len(output) <= 4 else display

# part 1
STATES = set()
for n in range(1, 3+1):
    for sequence in itertools.product(buttons, repeat=n):
        display = '0'
        for button in sequence:
            display = press(display, button)
        STATES.add(display)
print(sum(int(s) if s else 0 for s in STATES))

# part 2
def dfs(display, button):
    STATES.add((display, button))

    display = press(display, button)

    for button in buttons:
        if (display, button) not in STATES:
            dfs(display, button)

STATES = set()
display = '0'
for button in buttons:
    dfs(display, button)
reachable = set(int(d) for d, _ in STATES)
print(sum(reachable))        
    