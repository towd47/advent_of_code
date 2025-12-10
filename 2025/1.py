import readInput

lines = readInput.linesToList("1")
dial = 50
count = 0
count2 = 0

for line in lines:
	line = line.strip()
	direction = line[0]
	amt = int(line[1:])
	start = dial
	if direction == "L":
		amt *= -1
	dial += amt
	passes = abs(dial // 100)
	if start == 0 and direction == "L":
		passes -= 1
		if dial % 100 == 0:
			passes += 1
	count2 += passes
	dial = dial % 100
	if dial == 0:
		count += 1
		if direction == "L":
			count2 += 1

print(count)
print(count2)