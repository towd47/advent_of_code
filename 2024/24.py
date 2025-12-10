from readInput import yieldLines
import sys

def solve(filename='24'):
    lines = yieldLines(filename)

    vals = {}
    while (line := next(lines)) != '\n':
        line = line.strip()
        wire, val = line.split(': ')
        vals[wire] = int(val)

    xgates = []
    ygates = []
    zgates = []
    gateDict = dict()
    for line in lines:
        line = line.strip()
        ins, out = line.split(' -> ')
        ins = ins.split()
        gateDict[out] = ins
        if out.startswith('x'):
            xgates.append(out)
        if out.startswith('y'):
            ygates.append(out)
        if out.startswith('z'):
            zgates.append(out)

    xgates.sort()
    ygates.sort()
    zgates.sort()
    p1(zgates, vals.copy(), gateDict.copy())
    
    gates = list(gateDict.keys())
    gates.sort()
    f = open('graph.gv', 'w')
    f.write("digraph G {")
    for gate in gates:
        g1, fnc, g2 = gateDict[gate]
        f.write(f"\t{g1} -> {fnc}{gate}\n")
        f.write(f"\t{g2} -> {fnc}{gate}\n")
        f.write(f"\t{fnc}{gate} -> {gate}\n")
    f.write("}")
    # p2(zgates, vals, gateDict)


def calcZs(zgates, gates, vals):
    for z in zgates:
        calcVal(z, gates, vals)

def calcVal(gate, gates, vals):
    g1, fnc, g2 = gates[gate]
    if g1 not in vals:
        calcVal(g1, gates, vals)
    if g2 not in vals:
        calcVal(g2, gates, vals)
    vals[gate] = doOp(gates[gate], vals)

def arrToBinary(gates, vals):
    gates.reverse()
    s = ""
    for v in gates:
        s += str(vals[v])
    gates.reverse()
    return s

def p1(zgates, vals, gateDict):
    calcZs(zgates, gateDict, vals)
    s = arrToBinary(zgates, vals)
    print(int(s, 2)) 

def p2(zgates, vals, gateDict):
    zgates.sort()
    zfirst = zgates[0]
    zlast = zgates[-1]
    zgates.pop(0)
    zgates.pop()
    wrongGates = []
    wrongGates.extend(validatebase(zfirst, gateDict))
    for z in zgates:
        wrongGates.extend(validateAdder(z, vals, gateDict))
    wrongGates.extend(validatecin(zlast, gateDict))
    print(wrongGates)

def validateAdder(zgate, vals, gateDict):
    print(zgate)
    wrongGates = []
    g1, fnc, g2 = gateDict[zgate]
    xval = f"x{zgate[1:]}"
    yval = f"y{zgate[1:]}"
    wrongGates.extend(validatebase(zgate, gateDict))
    print(g1, fnc, g2)
    print(xval, yval)
    if gateDict[g1][0] in [xval, yval]:
        inval = g1
        cin = g2
    else:
        inval = g2
        cin = g1
    print(inval, cin)
    print(gateDict[inval])
    print(gateDict[cin])
    if gateDict[inval][1] != "XOR":
        wrongGates.append(inval)
    if zgate == "z01":
        wrongGates.extend(validatehalf(cin, gateDict))
    else:
        wrongGates.extend(validatecin(cin, gateDict))
    return wrongGates

def validatehalf(half, gateDict):
    wrongGates = []
    if gateDict[half][1] != "AND":
        wrongGates.append(half)
    return wrongGates

def validatebase(zgate, gateDict):
    wrongGates = []
    if gateDict[zgate][1] != "XOR":
        wrongGates.append(zgate)
    return wrongGates

def validatecin(cin, gateDict):
    wrongGates = []
    print(gateDict[cin])
    if gateDict[cin][1] != "OR":
        wrongGates.append(cin)
    cin1, _, cin2 = gateDict[cin]
    if gateDict[cin1][1] != "AND":
        wrongGates.append(cin1)
    if gateDict[cin2][1] != "AND":
        wrongGates.append(cin2)
    return wrongGates

def doOp(ins, vals):
    v1 = ins[0]
    v2 = ins[2]
    match ins[1]:
        case 'OR':
            return vals[v1] or vals[v2]
        case 'AND':
            return vals[v1] and vals[v2]
        case 'XOR':
            return vals[v1] ^ vals[v2]

if __name__ == '__main__':
    if len(sys.argv) >= 2:
        solve(sys.argv[1])
    else:
        solve()


