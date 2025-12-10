from readInput import linesToList
from grid import Grid, Node, Coord

lines = linesToList('7')
nodes = {}
startPos = None
row_count = len(lines)
for row_num, row in enumerate(lines):
	for col_num, val in enumerate(row):
		if val != '.':
			nodes[(row_num, col_num)] = val
			if val == 'S':
				startPos = (row_num, col_num)

splits = 0
lasersAtPos = {}
startNode = Node.fromRowCol(startPos[0], startPos[1])
nodesToCheck = [startNode]
checked = set()
while nodesToCheck:
	node = nodesToCheck.pop(0)
	pos = node.pos()
	if node.prev:
		lasersToAdd = lasersAtPos[node.prev.pos()]
	else:
		lasersToAdd = 1
	
	if pos in checked:
		lasersAtPos[pos] += lasersToAdd
		continue

	lasersAtPos[pos] = lasersToAdd
	checked.add(pos)
	row = pos[0]
	col = pos[1]
	if row + 1 >= row_count:
		continue

	if pos in nodes and nodes[pos] == '^':
		n1 = Node.fromRowCol(row+1, col-1, node)
		n2 = Node.fromRowCol(row+1, col+1, node)
		nodesToCheck.append(n1)
		nodesToCheck.append(n2)
		splits += 1
	else:
		nodesToCheck.append(Node.fromRowCol(row+1, col, node))

tot = 0
for pos in lasersAtPos:
	if pos[0] == row_count - 1:
		tot += lasersAtPos[pos]

print(splits)
print(tot)
