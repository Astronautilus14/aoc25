rows = [[y.strip() for y in x if y != ''] for x in open('inp.txt').read().split('\n')]

root = rows[0].index('S')
beams = set([root])

c = 0

for row in rows[1:]:
    nextBeams = set()
    for beam in beams:
        if row[beam] == '.':
            row[beam] = '|'
            nextBeams.add(beam)
        elif row[beam] == '^':
            row[beam] = '*'
            nextBeams.add(beam-1)
            row[beam-1] = '|'
            nextBeams.add(beam+1)
            row[beam+1] = '|'
    beams = nextBeams

for i, cell in enumerate(rows[-1]):
    if cell == '|':
        rows[-1][i] = 1

for i, row in enumerate(rows[:-1][::-1]):
    for j, cell in enumerate(row):
        rowBelow = len(rows)-i-1
        if cell == '|':
            row[j] = rows[rowBelow][j]
        elif cell == '*':
            row[j] = rows[rowBelow][j-1] + rows[rowBelow][j+1]

print(rows[1][root])