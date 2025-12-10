from readInput import linesToList, oneString
import re

def prod(arr):
	tot = 1
	for v in arr:
		tot = tot * v
	return tot

def sumOrProd(arr, op):
	if op == '+':
		return sum(arr)
	return prod(arr)

p1_rows = linesToList('6')

op_row = re.findall(r"[\+,\*]", p1_rows[-1])
p1_rows = [[matches for matches in re.findall(r"\d+", row)] for row in p1_rows[:-1]]
p1_rows = [list(row) for row in zip(*p1_rows)]
p1_rows = [[int(val) for val in row] for row in p1_rows]

tot = 0
for i, row in enumerate(p1_rows):
	tot += sumOrProd(row, op_row[i])

p2_rows = oneString('6').split('\n')
p2_rows = [list(row) for row in p2_rows[:-1]]
p2_rows = list(map(list, zip(*p2_rows)))
p2_rows = [[int(match) for match in re.findall(r"\d+", "".join(row))] for row in p2_rows]

tot2 = 0
nums = []
op_num = 0
for i, e in enumerate(p2_rows):
	if e:
		nums.extend(e)
	else:
		tot2 += sumOrProd(nums, op_row[op_num])
		nums = []
		op_num += 1
if nums:
	tot2 += sumOrProd(nums, op_row[op_num])

print(tot)
print(tot2)