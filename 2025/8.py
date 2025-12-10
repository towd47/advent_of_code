from readInput import linesToList
import math

def dist(p1, p2):
	return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2 + (p1[2] - p2[2])**2)

lines = linesToList('8')
coords = [tuple([int(val) for val in line.split(',')]) for line in lines]

distMap = {}
dists = []
for i, c1 in enumerate(coords[:-1]):
	for j, c2 in enumerate(coords[i+1:]):
		d = dist(c1, c2)
		distMap[d] = (c1, c2)
		dists.append(d)

dists.sort()
groups = []
count = 0
for i in range(1000):
	d = dists.pop(0)
	c1, c2 = distMap[d]
	c1Group = None
	c2Group = None
	for group in groups:
		if c1 in group:
			c1Group = group
		if c2 in group:
			c2Group = group
		if c1Group and c2Group:
			break
	if not c1Group and not c2Group:
		newGroup = set()
		newGroup.add(c1)
		newGroup.add(c2)
		groups.append(newGroup)
	elif not c1Group:
		c2Group.add(c1)
	elif not c2Group:
		c1Group.add(c2)
	elif c1Group != c2Group:
		c1Group.update(c2Group)
		groups.remove(c2Group)

groupSizes = []
for group in groups:
	groupSizes.append(len(group))
groupSizes.sort()
print(groupSizes[-3] * groupSizes[-2] * groupSizes[-1])

while len(groups[0]) < len(coords):
	d = dists.pop(0)
	c1, c2 = distMap[d]
	c1Group = None
	c2Group = None
	for group in groups:
		if c1 in group:
			c1Group = group
		if c2 in group:
			c2Group = group
		if c1Group and c2Group:
			break
	if not c1Group and not c2Group:
		newGroup = set()
		newGroup.add(c1)
		newGroup.add(c2)
		groups.append(newGroup)
	elif not c1Group:
		c2Group.add(c1)
	elif not c2Group:
		c1Group.add(c2)
	elif c1Group != c2Group:
		c1Group.update(c2Group)
		groups.remove(c2Group)
	if len(groups[0]) == len(coords):
		print(c1[0] * c2[0])
		break
