import readInput

lines = readInput.linesToList('3')
# lines = readInput.linesToList('test')

maxCols = len(lines[0]) - 1
maxRows = len(lines) - 1

treePoses = []

for row, line in enumerate(lines):
	for col, val in enumerate(line):
		if val == '#':
			pos = (row, col)
			treePoses.append(pos)

treeSet = set(treePoses)

squares = 0
rotatedSquares = 0

for i, pos in enumerate(treePoses):
	row = pos[0]
	col = pos[1]
	for j, pos2 in enumerate(treePoses[i+1:]):
		row2 = pos2[0]
		col2 = pos2[1]
		if col2 <= col:
			continue
		
		p3 = (row2 + col2 - col, col2 - row2 + row)
		p4 = (row + col2 - col, col - row2 + row)
		if p3 in treeSet and p4 in treeSet:
			rotatedSquares += 1
			if row == row2:
				squares += 1
	treeSet.remove(pos)

print(squares)
print(rotatedSquares)

