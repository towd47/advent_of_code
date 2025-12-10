class Grid:
	def __init__(self, rows, as_ints=False):
		self.nodes = {}
		for i, row in enumerate(rows):
			row = list(row)
			for j, val in enumerate(row):
				if as_ints:
					self.nodes[(i, j)] = Node.fromRowCol(i, j, int(val))
				else:
					self.nodes[(i, j)] = Node.fromRowCol(i, j, val)
		self.row_count = len(rows)
		self.col_count = len(rows[0])

	def getAdj(self, node):
		adj = []
		adjCoords = node.getAdjCoords()
		for coord in adjCoords:
			if coord.asTuple() in self.nodes:
				adj.append(self.nodes[coord.asTuple()])
		return adj

	def getNode(self, coord):
		return self.nodes[coord.asTuple()]

	def getNodeFromTup(self, tup):
		return self.nodes[tup]

class Node:
	def __init__(self, coord, prev=None, val=None):
		self.coord = coord
		self.prev = prev
		self.val = val

	@classmethod
	def fromCoord(cls, coord, val=None):
		return cls(coord, val)

	@classmethod
	def fromRowCol(cls, row, col, val=None):
		coord = Coord(row, col)
		return cls(coord, val)

	def getAdjCoords(self):
		return self.coord.getAdj()

	def pos(self):
		return self.coord.asTuple()

class Coord:
	def __init__(self, row, col):
		self.row = row
		self.col = col

	def getAdj(self):
		adj = []
		for i in range(-1, 2):
			for j in range(-1, 2):
				if i == 0 and j == 0:
					continue
				row_pos = self.row + i
				col_pos = self.col + j
				coord = Coord(row_pos, col_pos)
				adj.append(coord)
		return adj

	def asTuple(self):
		return (self.row, self.col)

	def getDist(self, c2):
		return abs(self.row - c2.row) + abs(self.col - c2.col)

	def getArea(self, c2):
		return (abs(self.row - c2.row) + 1) * (abs(self.col - c2.col) + 1)

	def __str__(self):
		return self.asTuple()