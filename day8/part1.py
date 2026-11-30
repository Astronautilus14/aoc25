boxes = [tuple(map(int,x.split(','))) for x in open('./day8/inp.txt').read().split('\n')]

distancesSquared = []

for i, box1 in enumerate(boxes[:-1]):
    for j, box2 in enumerate(boxes[i+1:]):
        dist = (box1[0] - box2[0])**2 + (box1[1] - box2[1])**2 + (box1[2] - box2[2])**2
        distancesSquared.append((box1, box2, dist))

distancesSquared.sort(key=lambda x: x[2])

circuits = [set([b]) for b in boxes]

for box1, box2, _ in distancesSquared[:1000]:
    for circuit1 in circuits:
        if box1 in circuit1:
            for circuit2 in circuits:
                if circuit1 == circuit2:
                    continue

                if box2 in circuit2:
                    # Merge
                    for b in circuit2:
                        circuit1.add(b)
                    circuit2.clear()

                    break

            break

circuitSizes = [len(c) for c in circuits]
circuitSizes.sort(reverse=True)

print(circuitSizes[0] * circuitSizes [1] * circuitSizes [2])