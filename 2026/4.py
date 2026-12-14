import cmdArgs
import readInput

lines = readInput.linesToList(cmdArgs.testFileOrDefault('4'))

def minForLine(line):
	lineSet = set(line)
	minPos = len(lineSet)
	if '?' in lineSet:
		minPos -= 1
	if minPos <= 1:
		return 1

	for i in range(minPos, len(line)):
		if validForLength(line, i):
			return i
	
	return len(line) 

def validForLength(line, length):
	for i in range(length):
		subset = set(line[i::length])
		if len(subset) > 2 or (len(subset) > 1 and '?' not in subset):
			return False
	return True
		
tot = 0
for line in lines:
	tot += minForLine(line)
print(tot)

fullInput = ''.join(lines)
print(minForLine(fullInput))
