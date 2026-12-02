import readInput

lines = readInput.oneString('2').strip()

colorDict = {
	'r': 0,
	'o': 1,
	'y': 2,
	'g': 3,
	'b': 4,
	'v': 5
	}

orderColor = colorDict.copy()
orderColor['r'] = 6
def dist(a, b):
	v1 = colorDict[a]
	v2 = colorDict[b]
	res = v2 - v1
	if res == 0:
		res = 6
	if res < 0:
		res = 6 + res
	return res

def totDist(str):
	lastPos = 'r'
	d = 0
	for c in str:
		d += dist(lastPos, c)
		lastPos = c
	return d

print(totDist(lines))	
lines = list(lines)
lines.sort(key=lambda x: orderColor[x])
lines.reverse()
print(totDist(lines))
