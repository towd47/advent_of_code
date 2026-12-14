import readInput
import cmdArgs
import math

lines = readInput.linesToList(cmdArgs.testFileOrDefault('6'))

lightMap = {}

for line in lines:
	a, b = line.split('-')
	goesTo = set(b.split(','))
	if a not in lightMap:
		lightMap[a] = goesTo
	else:
		lightMap[a].update(goesTo)
	for v in goesTo:
		if v in lightMap:
			lightMap[v].add(a)
		else:
			lightMap[v] = set()
			lightMap[v].add(a)

corners = []
for v in lightMap:
	if len(lightMap[v]) == 2:
		corners.append(v)

pointsToCheck = corners
visited = {}
for c in corners:
	visited[c] = 0

lastChecked = None
while pointsToCheck:
	p = pointsToCheck.pop(0)
	lastChecked = p
	nextPoints = lightMap[p]
	for np in nextPoints:
		if np not in visited:
			visited[np] = visited[p] + 1
			pointsToCheck.append(np)
	
print(lastChecked)

center = lastChecked
distsFromCenter = {}
for v in visited:
	distsFromCenter[v] = visited[center] - visited[v]

coords = {}
coords[center] = (0, 0)

centerAdjs = sorted(list(lightMap[center]))
c1 = centerAdjs[0]
coords[c1] = (0, -1)
c1adj = lightMap[c1]
found = False
for v in centerAdjs[1:]:
	overlap = lightMap[v] & c1adj	
	if len(overlap) == 2:
		if found:
			coords[v] = (-1, 0)
		else:
			coords[v] = (1, 0)
			found = True
	else:
		coords[v] = (0, 1)

coordsToCheck = []
for c in centerAdjs:
	cadj = lightMap[c]
	for c1 in cadj:
		if c1 not in coords:
			coordsToCheck.append(c1)

coordsToCheck = list(set(coordsToCheck))

while coordsToCheck:
		c = coordsToCheck.pop(0)
		cadj = lightMap[c]
		existing = []
		for adj in cadj:
			if adj in coords:
				existing.append(coords[adj])
			else:
				if adj not in coordsToCheck:
					coordsToCheck.append(adj)
		if len(existing) == 1:
			coord = existing[0]
			if abs(coord[0]) > abs(coord[1]):
				if coord[0] > 0:
					coords[c] = (coord[0] + 1, coord[1])
				else:
					coords[c] = (coord[0] - 1, coord[1])
			else:
				if coord[1] > 0:
					coords[c] = (coord[0], coord[1] + 1)
				else:
					coords[c] = (coord[0], coord[1] - 1)
		else:
			if abs(existing[0][0]) > abs(existing[1][0]):
				coords[c] = (existing[0][0], existing[1][1])
			else:
				coords[c] = (existing[1][0], existing[0][1])

coordsToVal = {}
for c in coords:
	coordsToVal[coords[c]] = c
actual1 = (30, 47)
diff = (actual1[0] - coords['1'][0], actual1[1] - coords['1'][1])

def addCoords(c1, c2):
	return (c1[0] + c2[0], c1[1] + c2[1])

print(addCoords(coords['1'], diff))
print(addCoords(coords['2'], diff))
print(addCoords(coords['3'], diff))
print(addCoords(coords['2026'], diff))




