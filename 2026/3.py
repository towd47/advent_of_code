import readInput

lines = readInput.linesToList('3')
# lines = readInput.linesToList('test')

maxCols = len(lines[0]) - 1
maxRows = len(lines) - 1

treePoses = []
rowPoses = {}
colPoses = {}

for row, line in enumerate(lines):
	for col, val in enumerate(line):
		if val == '#':
			pos = (row, col)
			treePoses.append(pos)
			if row in rowPoses:
				rowPoses[row].add(pos)
			else:
				rowPoses[row] = set()
				rowPoses[row].add(pos)
			if col in colPoses:
				colPoses[col].add(pos)
			else:
				colPoses[col] = set()
				colPoses[col].add(pos)

treeSet = set(treePoses)

squares = 0
rectangles = 0

for pos in treePoses:
	row = pos[0]
	col = pos[1]
	rowPoses[row].remove(pos)
	colPoses[col].remove(pos)
	if row == maxRows or col == maxCols:
		treeSet.remove(pos)
		continue
	
	posesInRow = rowPoses[row]	
	posesInCol = colPoses[col]
	for v in posesInRow:
		for v2 in posesInCol:
			if (v2[0], v[1]) in treeSet:
				rectangles += 1 
				if v2[0] - row == v[1] - col:
					squares += 1
	print(squares)
	treeSet.remove(pos)

print(squares)

