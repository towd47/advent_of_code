import readInput
import cmdArgs
import math

def coordAdd(c1, c2):
	return (c1[0] + c2[0], c1[1] + c2[1])

lines = readInput.linesToList(cmdArgs.testFileOrDefault('7'))
others = []
poses = {}

for line in lines:
	if 'at' in line:
		parts = line.split(' ')
		coordParts = parts[-1].split(',')
		poses[parts[0]] = (int(coordParts[0]), int(coordParts[1]))
	else:
		others.append(line)

def doFrom(line, poses):
	parts = line.split(' ')
	a = parts[0]
	f = parts[-1]
	if f not in poses:
		return None

	coordParts = parts[2].split(',')
	coordDist = (int(coordParts[0]), int(coordParts[1]))
	return (a, coordAdd(poses[f], coordDist))

def doBetween(line, poses):
	parts = line.split(' ')
	a = parts[0]
	b = parts[3]
	c = parts[-1]
	if b not in poses or c not in poses:
		return None

	middle = (abs(poses[b][0] - poses[c][0]) // 2 + min(poses[b][0], poses[c][0]), abs(poses[b][1] - poses[c][1]) // 2 + min(poses[b][1], poses[c][1]))

	return (a, (middle))

def solvePoses(poses, others):
	numSinceLastChange = 0
	pos = 0
	while others and numSinceLastChange < len(others):
		line = others[pos]
		res = None
		if 'from' in line:
			res = doFrom(line, poses)
		else:
			res = doBetween(line, poses)

		if res == None:
			numSinceLastChange += 1
			pos += 1
			pos = pos % len(others)
			continue

		poses[res[0]] = res[1]
		others.pop(pos)
		numSinceLastChange = 0
		pos = pos % len(others)

	return (poses, others)



(poses, others) = solvePoses(poses, others)
print(poses['SHOVEL'])

def slope(p1, p2):
	yDiff = p2[1] - p1[1]
	xDiff = p2[0] - p1[0]
	if xDiff == 0:
		return -1
	return yDiff / xDiff

points = list(poses.values())

slopes = {}
for i, p1 in enumerate(points):
	for p2 in points[i+1:]:
		s = slope(p1, p2)
		if s not in slopes:
			slopes[s] = set()
		slopes[s].add(p1)
		slopes[s].add(p2)

counts = [len(x) for x in slopes.values()]
counts.sort(reverse=True)

highestSlopes = {}
for s in slopes:
	if len(slopes[s]) > counts[50]:
		highestSlopes[s] = slopes[s]

def intersectionPoint(l1, l2):
	(p1, p2) = l1[:2]
	(p3, p4) = l2[:2]
	(x1, y1) = p1
	(x2, y2) = p2
	(x3, y3) = p3
	(x4, y4) = p4
	denom = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
	if denom == 0:
		denom = .00000000000001
	px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / denom
	py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / denom
	return (px, py)

def lineLength(l):
	maxDist = 0
	l = list(l)
	highestPs = None
	for i, p1 in enumerate(l):
		for p2 in l[i+1:]:
			if dist(p1, p2) > maxDist:
				highestPs = (p1, p2)
			maxDist = max(dist(p1, p2), maxDist)
	(p1, p2) = highestPs
	midPoint = (max(p2[0], p1[0]) - min(p2[0], p1[0]), max(p2[1], p1[1]) - min(p2[1], p1[1]))
	return (maxDist, midPoint)

def dist(p1, p2):
	return math.sqrt((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2)

# keys = sorted(list(highestSlopes.keys()))
# points = [highestSlopes[key] for key in keys]
keys = sorted(list(slopes.keys()))
points = [slopes[key] for key in keys]
for i, p in enumerate(points):
	for j, p2 in enumerate(points[i+1:]):
		intP = intersectionPoint(list(p), list(p2))
		if intP[0] % 1 == 0 and keys[i] * keys[j] == -1:
			print(len(p), len(p2))
			print(lineLength(p), lineLength(p2), abs(lineLength(p)[0] - lineLength(p2)[0]))
			print(keys[i] * keys[j])
			print(intersectionPoint(list(p), list(p2)))
			print('-----------------------')


# (11189.0, 11002.0)
# (11355,11265)
# (12379,17537)
# (11608.0, 11101.0)
# 11899,11579
# 	



# xCoords = [x[0] for x in points]
# yCoords = [x[1] for x in points]
# minX = min(xCoords)
# minY = min(yCoords)
# xCoords = [x - minX for x in xCoords]
# yCoords = [y - minY for y in yCoords]
# xCoords = [x // 30 for x in xCoords]
# yCoords = [y // 30 for y in yCoords]
# maxX = max(xCoords)
# maxY = max(yCoords)

# points = set(zip(xCoords, yCoords))

# for i in range(maxY, -1, -1):
# 	line = ''
# 	for j in range(maxX, -1, -1):
# 		if (j, i) in points:
# 			line += '.'
# 		else:
# 			line += ' '
# 	print(line)


# def countTerms(others):
# 	places = {}
# 	for line in others:
# 		splitLine = line.split(' ')
# 		if 'from' in line:
# 			a = splitLine[0]
# 			b = splitLine[-1]
# 			if a not in places:
# 				places[a] = 0
# 			places[a] += 1
# 			if b not in places:
# 				places[b] = 0
# 			places[b] += 1
# 		else:
# 			a = splitLine[0]
# 			b = splitLine[-1]
# 			c = splitLine[3]
# 			if a not in places:
# 				places[a] = 0
# 			places[a] += 1
# 			if b not in places:
# 				places[b] = 0
# 			places[b] += 1
# 			if c not in places:
# 				places[c] = 0
# 			places[c] += 1
# 	print(places)
# 	maxCount = 0
# 	maxPlace = None
# 	for p in places:
# 		if places[p] > maxCount:
# 			maxCount = places[p]
# 			maxPlace = p
# 	print(maxCount)
# 	return maxPlace

# maxPlace = countTerms(others)
# unrelatedPoses[maxPlace] = (0,0)
# (newPoses, newOthers) = solvePoses(unrelatedPoses, others)
