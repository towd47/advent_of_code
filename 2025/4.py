from grid import Grid, Node
from readInput import linesToList

lines = linesToList('4')
grid = Grid(lines)

count = 0
for node in grid.nodes.values():
	adj = grid.getAdj(node)
	adj_tot = 0
	for n in adj:
		if n.val == '@':
			adj_tot += 1
	if node.val == '@' and adj_tot < 4:
		count += 1
print(count)

changed = True
count = 0
boxNodes = {}
for tup in grid.nodes:
	if grid.getNodeFromTup(tup).val == '@':
		boxNodes[tup] = grid.getNodeFromTup(tup)
while changed:
	tups_to_remove = []
	changed = False
	for tup in boxNodes:
		node = grid.getNodeFromTup(tup)
		adj = grid.getAdj(node)
		adj_tot = 0
		for n in adj:
			if n.val == '@':
				adj_tot += 1
		if node.val == '@' and adj_tot < 4:
			count += 1
			node.val = '.'
			tups_to_remove.append(tup)
			changed = True
	for t in tups_to_remove:
		del boxNodes[t]
		
print(count)