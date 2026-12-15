import readInput
import cmdArgs
import math

lines = readInput.linesToList(cmdArgs.testFileOrDefault('8'))
seed = list(lines[0].split(' ')[-1])
start = int(lines[1].split(' ')[-1])
length = int(lines[2].split(' ')[-1])
seedLen = len(seed)

def factor(totalAmt):
	return (1 + math.sqrt(1 - 8 * totalAmt * -1)) / 4

def startPosReduced(startPos):
	if startPos <= seedLen:
		return (startPos, 0)
	avg = factor(startPos - seedLen)
	iters = (startPos - seedLen) / avg
	if iters % 1 == 0:
		neededIters = int(iters)
	else:
		neededIters = math.ceil(iters)
	neededAvg = (neededIters + 1) / 2
	iters = int(iters)
	avg = (iters + 1) / 2
	res = int(neededIters * neededAvg - startPos + seedLen)
	startPos = neededIters + res
	return (startPos, neededIters)

def getBasePoses(startPos, length):
	poses = []
	for pos in range(startPos, startPos + length):
		while pos > seedLen:
			pos = startPosReduced(pos)[0]
		poses.append(pos)
	return poses

def solve(start, length):
	poses = getBasePoses(start, length)
	pword = ''
	for pos in poses:
		pword += seed[pos - 1]
	print(pword)

solve(start, length)
solve(start + 100000000000000, length)