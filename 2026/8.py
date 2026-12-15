import readInput
import cmdArgs
import math

lines = readInput.linesToList(cmdArgs.testFileOrDefault('8'))
seed = list(lines[0].split(' ')[-1])
seedLen = len(seed)
start = int(lines[1].split(' ')[-1])
length = int(lines[2].split(' ')[-1])

# iteration = 1
# while len(seed) < start + length:
# 	seed.extend(seed[iteration-1:iteration+iteration-1][::-1])
# 	iteration += 1

# print(''.join(seed[start-1:start+length-1]))
# print(iteration)

# startSquare = math.ceil(math.sqrt(start + length - 1))
iteration = 1
# while len(seed) < start + length:
# 	seed.extend(seed[iteration-1:iteration+iteration-1][::-1])
# 	iteration += 1

# print(''.join(seed))
# print(iteration)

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

# (newStart, iters) = startPosReduced(100000000000000 + start)
# (newStart, iters) = startPosReduced(start)
# print(newStart)

# def getPoses(newStart, iters, length):
# 	poses = []
# 	chars = 0
# 	offset = 0
# 	while chars < length:
# 		if iters == 0:
# 			amt = min(seedLen - newStart + 1, length - chars)
# 			poses.append((newStart, amt))
# 			iters += 1
# 			newStart += amt
# 			chars += amt
# 			offset = 1
# 		elif newStart + offset > seedLen + (startPosReduced(iters)[0] * (startPosReduced(iters)[0] + 1) // 2):
# 			poses.append((newStart, offset))
# 			newStart = max((iters + 1) * 2 - 1, newStart + offset)
# 			iters = iters + 1
# 			chars += 1
# 			offset = 1
# 		else:
# 			chars += 1
# 			offset += 1
# 		print(chars, offset, poses)
# 	if offset > 0:
# 		poses.append((newStart, offset - 1))
# 	return poses

def getPoses(newStart, iters, length):
	poses = []
	chars = 0
	offset = 0
	needsSub = False
	if iters > 0 and newStart <= seedLen and length <= seedLen:
		nstart = newStart
		while chars < length:
			poses.append((nstart, 1))
			nstart -= 1
			chars += 1
		return poses
	while offset + chars < length:
		offset += 1
		# print(newStart, offset, iters, chars, length)
		a2 = seedLen + 1
		if needsSub:
			a2 = seedLen
		if newStart - offset < max(iters, a2):
			amt = newStart
			if needsSub:
				amt -= offset - 1
			poses.append((amt, max(offset, 1)))
			nstart = (iters + 1) * 2 - 1
			if nstart <= seedLen:
				newStart = newStart + offset
				needsSub = False
			else:
				newStart = nstart
				needsSub = True
			iters = iters + 1
			chars += offset
			offset = 0
		
	if offset > 0:
		poses.append((newStart - (length - chars) + 1, length - chars))
	return poses

def getBasePoses(startPos, length):
	poses = []
	print(startPos)
	print(length)
	for pos in range(startPos, startPos + length):
		while pos > seedLen:
			pos = startPosReduced(pos)[0]
		poses.append(pos)
	return poses

poses = getBasePoses(start, length)
pword = ''
for pos in poses:
	pword += seed[pos - 1]
print(pword)

poses = getBasePoses(start + 100000000000000, length)
pword = ''
for pos in poses:
	pword += seed[pos - 1]
print(pword)

# def getBasePoses(startPos):
# 	poses = [(startPos, length)]
# 	newPoses = []
# 	iterCount = 0
# 	while poses != newPoses:
# 		# print(poses)
# 		if newPoses:
# 			poses = newPoses.copy()
# 			newPoses = []
# 		for pos in poses:
# 			(newStart, iters) = startPosReduced(pos[0])
# 			if pos[1] == 1:
# 				ps = [(newStart, 1)]
# 			else:
# 				ps = getPoses(newStart, iters, pos[1])
# 			if iterCount % 2 == 1:
# 				ps = ps[::-1]
# 			newPoses.extend(ps)
# 		iterCount += 1
# 		print(newPoses)
# 		# input()
# 	return (newPoses, iterCount)

# (poses, iterCount) = getBasePoses(start)
# if iterCount % 2 == 1:
# 	poses = poses[::-1]

# pword = ''
# for pos in poses:
# 	pword += seed[pos[0] - 1]

# print(pword)

# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
#               debcaec
# dceacbed
# 435132
# poses = getPoses(newStart, iters, length)

# newPoses = []
# for pos in poses:
# 	(newStart, iters) = startPosReduced(pos[0])
# 	poses = getPoses(newStart, iters, pos[1])
# 	print(pos, poses)
# 	newPoses.extend(poses)

# print(newPoses)

# poses = newPoses
# newPoses = []
# for pos in poses:
# 	(newStart, iters) = startPosReduced(pos[0])
# 	poses = getPoses(newStart, iters, pos[1])
# 	print(pos, poses)
# 	newPoses.extend(poses)

# print(newPoses)

# poses = newPoses
# newPoses = []
# for pos in poses:
# 	(newStart, iters) = startPosReduced(pos[0])
# 	poses = getPoses(newStart, iters, pos[1])
# 	print(pos, poses)
# 	newPoses.extend(poses)

# print(newPoses)
# print(''.join(seed[newStart:newStart+length][::-1]))

# while iteration < iters + 2:
# 	seed.extend(seed[iteration-1:iteration+iteration-1][::-1])
# 	iteration += 1

# pword = ''
# offset = 0
# while len(pword) < length:
# 	pword += seed[newStart - 1 - offset]
# 	offset += 1
# 	if newStart - offset < iters:
# 		newStart = (iters + 1) * 2 - 1
# 		offset = 0
# # print(''.join(seed[newStart:newStart+length][::-1]))
# print(pword)
# print(seed[iters + res + 1:iters + res + 16 + 1])
# print(startSquare)
# tpnvcjwbjtbvcjtp
# ptjcvbtjbwjcvnpt

# recurse!!

# pwbtjcvnpbwjtbvcjtpnvcjwbpnvctjwbpnvvbtjwbpnjcvbtjwbpptjcvbtjwbvnptjcvbtjwjcvn ptjcvbtjbwjcvnpt jcvbtnpbwjcvnptjcvbcvnpbwjcvnptjcv

# pwbtjcvnpbwjtbvcjtpnvcjwbpnvctjwbpnvvbtjwbpnjcvbtjwbpptjcvbtjwbvnptjcvbtjwjcvn ptjcvbtjbwjcvnpt jcvbtnpbwjcvnptjcvbcvnpbwjcvnptjcv
# starts at char 79 (array pos 78)
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc

# Seed: pwbtjcvn
# Password start: 1344
# Password length: 16

# 36.6606055596 * 2 + 8

# 3 5 15
# 4 7 28
# 5 9 45
# x * (x * 2 - 1) = added - 8
# x * (x * 2 - 1) = 1352
# x * 2x - x = 1352
# 2x^2 - x = 1352
# 2x^2 - x - 1352 = 0
# x = (-1 + sqrt(-1 ^ 2 - 4 * 2 * 1360) / 2 * 2)
# ceil(factor) * 2 iterations needed


# factor -> avg, then find iterations with tot / avg
# round both down
# total - interations * avg = starting position


# 22360680

# edebcaac
# caacbede
# edebcaecdebccaedcdebcaecdebc



# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
# 