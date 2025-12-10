from readInput import linesToList

def valInRanges(val, ranges):
	for r in ranges:
		if valInRange(val, r):
			return True
	return False

def valInRange(val, r):
	return val >= r[0] and val <= r[1]

lines = linesToList('5')
index = lines.index("")
ranges = lines[:index]
vals = lines[index+1:]

ranges = [rang.split("-") for rang in ranges]
ranges = [[int(r[0]), int(r[1])] for r in ranges]
vals = [int(val) for val in vals]

count = 0
for val in vals:
	if valInRanges(val, ranges):
		count += 1

print(count)

ranges.sort()
i = 0
while i < len(ranges) - 1:
	r1 = ranges[i]
	r2 = ranges[i+1]
	if r1[1] >= r2[0]:
		if r2[1] > r1[1]:
			r1[1] = r2[1]
		ranges.pop(i + 1)
	else:
		i += 1

tot = 0
for r in ranges:
	tot = tot + r[1] - r[0] + 1
print(tot)