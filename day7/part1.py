rows = [[y.strip() for y in x if y != ''] for x in open('inp.txt').read().split('\n')]

beams = set([rows[0].index('S')])

c = 0

for row in rows[1:]:
    nextBeams = set()
    for beam in beams:
        if row[beam] == '.':
            #row[beam] = '|'
            nextBeams.add(beam)
        elif row[beam] == '^':
            c += 1
            nextBeams.add(beam-1)
            #row[beam-1] = '|'
            nextBeams.add(beam+1)
            #row[beam+1] = '|'
    beams = nextBeams

print(c)