# 10703 too low

def app9(v):
	return int(str(v) + '9')

def div2(v):
	return v // 2

def div3(v):
	return v // 3

def x9(v):
	return v * 9

def do1to9(v):
	v = str(v)
	v = v.replace('1', '9')
	return int(v)

def x6(v):
	return v * 6

def bksp(v):
	return v // 10

def oct(v):
	return int(f'{v:o}')

def app3(v):
	return int(str(v) + '3')

def do0to9(v):
	v = str(v)
	v = v.replace('0', '9')
	return int(v)

def app6(v):
	return int(str(v) + '6')

funcs = [div3, x9, do1to9, x6, bksp, oct, app3, do0to9, app6]
# funcs = [app9, x9, div2, do1to9, oct, bksp]

def applyFuncs(vals, funcs):
	newVals = set()
	for v in vals:
		for f in funcs:
			newVals.add(f(v))
	return newVals

vals = set()
vals.add(0)
allVals = vals

for i in range(3):
	vals = applyFuncs(vals, funcs)
	allVals.update(vals)	
print(sum(allVals))


vals = set()
vals.add(0)
allVals = vals
checkedVals = set()
valsToCheck = [0]

while valsToCheck:
	v = valsToCheck.pop()
	checkedVals.add(v)
	newVals = applyFuncs([v], funcs)
	for v in newVals:
		if v > 9999:
			continue
		allVals.add(v)
		if v not in checkedVals:
			valsToCheck.append(v)

print(sum(allVals))


