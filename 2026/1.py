import readInput
import math

def solve(vals):
	counts = {}
	for val in vals:
		if val in counts:
			counts[val] += 1
		else:
			counts[val] = 1

	sorted_vals = sorted(counts.values())
	highest = sorted_vals[::-1][:3]
	lowest = sorted_vals[:3]
	highestKeys = []
	lowestKeys = []
	for key in counts:
		if counts[key] in highest:
			highestKeys.append(key)
		if counts[key] in lowest:
			lowestKeys.append(key)
	
	print(math.prod(highestKeys))
	print(math.prod(lowestKeys))

lines = readInput.linesToList("1")
vals = [int(x) for x in lines]

solve(vals)