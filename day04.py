from itertools import product
from math import ceil

from aoc import get_input


class Conflict(ValueError):
    pass

colors = 'roygbv'

barcodes = get_input(day=4)
# barcodes = """rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???""".splitlines()


def stack_hints(barcode, L):
    hints = ['?'] * L

    for i in range(int(ceil(len(barcode)/ L))):
        info = barcode[i*L:(i+1)*L]
        for j, c in enumerate(info):
            if hints[j] == '?':
                hints[j] = c
            elif c != '?' and c != hints[j]:
                raise Conflict
    return ''.join(hints)
            

def permuter(barcode, L):
    patt = list(barcode[:L])
    needed = patt.count('?')
    if not needed:
        yield patt
    else:
        for varchars in product(colors, repeat=needed):
            if not varchars:
                continue
            varchars_iter = iter(varchars)
            yield ''.join(c if c != '?' else next(varchars_iter) for c in patt)


def brutefore(barcode):
    for L in range(1, len(barcode)+1):
        for instr in permuter(barcode, L):
            instr = ''.join(instr)
            fixed = (instr * int(ceil(len(barcode) / len(instr))))[:len(barcode)]
            for a, b in zip(barcode, fixed, strict=True):
                if not (a == '?' or a == b):
                    break
            else:
                return instr
    raise ValueError

print(sum(len(brutefore(b)) for b in barcodes))



barcode = ''.join(barcodes)
for L in range(1, len(barcode)):
    try:
        hints = stack_hints(barcode, L)
        break
    except Conflict:
        pass
print(len(hints))
# print(len(brutefore(hints)))