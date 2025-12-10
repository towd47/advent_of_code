from readInput import linesToList

def maxValue(row, spotsLeft):
	if spotsLeft == 1:
		relevant_row = row
	else:
		relevant_row = row[:-spotsLeft + 1]
	maxVal = max(relevant_row)
	maxIndex = row.index(maxVal)
	return (maxVal, row[maxIndex + 1:])

def totForRows(rows, length_of_vals):
	all_vals = []
	for row in rows:
		tot = ""
		for spotsLeft in range(length_of_vals, 0, -1):
			val, row = maxValue(row, spotsLeft)
			tot += val
		all_vals.append(int(tot))
	return all_vals

rows = linesToList('3')
print(sum(totForRows(rows, 2)))
print(sum(totForRows(rows, 12)))
