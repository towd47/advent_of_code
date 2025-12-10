from grid import Coord
from readInput import linesToList

rows = linesToList('9')
rows = [row.split(",") for row in rows]
coords = [Coord(int(row[0]), int(row[1])) for row in rows]

area_map = {}
for i, c1 in enumerate(coords[:-1]):
	for j, c2 in enumerate(coords[i+1:]):
		d = c1.getArea(c2)
		area_map[d] = (c1, c2)

areas = list(area_map.keys())
areas.sort()

print(areas[-1])