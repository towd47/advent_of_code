from readInput import oneString

def repeatedNums(rang):
	half = len(rang[0]) // 2
	if rang[0][:half] < rang[0][half:]:
		rang[0] = str(int(rang[0][:half]) + 1) * 2
	else:
		rang[0] = rang[0][:half] * 2
	if rang[1][:half] > rang[1][half:]:
		rang[1] = str(int(rang[1][:half]) - 1) * 2
	else:
		rang[1] = rang[1][:half] * 2
	if rang[0] <= rang[1]:
		diff_range = range(int(rang[0][:half]), int(rang[1][:half]) + 1)
		return [str(x) * 2 for x in diff_range]
	return []

def truncateRang(rang):
	if len(rang[0]) % 2 != 0:
		rang[0] = "1" + "0" * len(rang[0])
	if len(rang[1]) % 2 != 0:
		rang[1] = "9" * (len(rang[1]) - 1)
	return rang

def trimRangs(ranges):
	newRanges = []
	for rang in ranges:
		if int(rang[0]) < int(rang[1]):
			newRanges += [rang]
	return newRanges

def splitRang(rang):
	if len(rang[0]) != len(rang[1]):
		newR = [rang[0], "9" * len(rang[0])]
		newR2 = ["10" + "0" * len(rang[0]), rang[1]]
		return [newR, splitRang(newR2)]
	return [rang]

def repeatedPatterns(ranges):
	repeats = []
	for rang in ranges:
		int_rang = range(int(rang[0]), int(rang[1]))
		repeats.extend(idRepeats(int_rang))
	return repeats

def idRepeats(int_rang):
	repeat_ids = []
	for v in int_rang:
		for i in range(1, len(str(v)) // 2 + 1):
			if doesRepeat(str(v)[:i], v):
				repeat_ids.append(v)
				break
	return repeat_ids

def doesRepeat(part, num):
	num = str(num)
	part = str(part)
	if len(num) % len(part) != 0:
		return False
	while len(num) > 0:
		if not num.startswith(part):
			return False
		num = num[len(part):]
	return True


data = oneString('2')
ranges = data.split(",")
original_ranges = [[rang.split("-")[0], rang.split("-")[1]] for rang in ranges]
ranges = [[rang.split("-")[0], rang.split("-")[1]] for rang in ranges]
ranges = [truncateRang(rang) for rang in ranges]
ranges = trimRangs(ranges)
newRanges = []
for rang in ranges:
	newRanges.extend(splitRang(rang))
ranges = newRanges
repeat_ids = []
[repeat_ids.extend(repeatedNums(rang)) for rang in ranges]
tot = sum([int(num) for num in repeat_ids])
print(tot)
repeat_ids = repeatedPatterns(original_ranges)
tot2 = sum(repeat_ids)
print(tot2)

