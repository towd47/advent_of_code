from readInput import linesToList
from heapq import heappush, heappop
from collections import Counter

class Machine:
	def __init__(self, line):
		vals = line.split(" ")
		state = list(vals[0][1:-1])
		stateList = []
		for v in state:
			if v == '.':
				stateList.append(False)
			else:
				stateList.append(True)
		self.goalState = tuple(stateList)
		self.state = [False] * len(self.goalState)
		joltage = vals[-1][1:-1].split(",")
		self.joltageGoal = [int(j) for j in joltage]
		self.joltage = [0] * len(self.joltageGoal)
		buttons = vals[1:-1]
		self.buttons = []
		for button in buttons:
			vals = button[1:-1].split(",")
			vals = [int(v) for v in vals]
			self.buttons.append(tuple(vals))
		self.visited_states = {}
		self.visited_states[tuple(self.state)] = 0
		self.visited_states_joltage = {}
		self.visited_states_joltage[tuple(self.joltage)] = 0

	def pressButtons(self):
		statesToCheck = []
		heappush(statesToCheck, (0, self.state))
		while statesToCheck:
			presses, self.state = heappop(statesToCheck)
			for button in self.buttons:
				state = self.pressButton(button)
				if tuple(state) in self.visited_states:
					continue

				self.visited_states[tuple(state)] = presses + 1
				if tuple(state) == self.goalState:
					return

				heappush(statesToCheck, (presses + 1, state))

	def pressButton(self, button):
		state = self.state[:]
		for b in button:
			state[b] = not state[b]
		return state

	def minToGoal(self):
		if self.goalState not in self.visited_states:
			return None
		return self.visited_states[self.goalState]

	def solveJoltage(self):
		groups = {}
		for i in range(len(self.joltage)):
			group = set()
			for button in self.buttons:
				if i in button:
					group.add(button)
			groups[i] = group

		count = 0
		changes = True
		while changes and groups:
			# print(groups)
			# print(self.joltageGoal)
			changes = False
			changes = self.removeDuplicateSets(groups)
			# print("*****")
			# print(groups)
			# print(self.joltageGoal)
			if not changes:
				changes, amt = self.findMostCommonAndReduce(groups)
				count += amt
				# print("*****")
				# print(groups)
				# print(self.joltageGoal)
			# print(changes)
		count = count + sum(self.joltageGoal)
		# print("COUNT: ", count)
		return count

	def removeDuplicateSets(self, groups):
		changed = False
		i = 0
		while i < len(groups) - 1:
			keys = list(groups.keys())
			deleted = False
			for j in range(i+1, len(groups)):
				s1 = groups[keys[i]]
				s2 = groups[keys[j]]
				if s1 == s2:
					del groups[keys[i]]
					self.joltageGoal[keys[i]] = 0
					deleted = True
					changed = True
					break
			if not deleted:
				i += 1
		return changed

	def findMostCommonAndReduce(self, groups):
		changed = False
		sets = groups.values()
		l = [x for xs in list(map(list, sets)) for x in xs]
		counts = Counter(l)
		mostCommonButton = counts.most_common(1)[0][0]
		if counts.most_common(1)[0][1] == 1:
			return changed, 0

		changed = True
		min_val = max(self.joltageGoal)
		indicies = []
		for index in groups:
			group = groups[index]
			if mostCommonButton in group:
				indicies.append(index)
		for index in indicies:
			min_val = min(min_val, self.joltageGoal[index])
		for index in indicies:
			self.joltageGoal[index] -= min_val
			if self.joltageGoal[index] == 0:
				for index2 in indicies:
					if index2 in groups:
						groups[index2] = groups[index2] - groups[index]
				del groups[index]
		for index in list(groups.keys()):
			if not groups[index]:
				del groups[index]

		return changed, min_val

# set reduction if
# 	- a set is identical
# 		remove one, they must have same values
# 	- a set is a subset
# 		remove subset and reduce by subset amount
# 	- most overlapping set
# 		reduce all by lowest, add value to count
# 	- set only overlaps with one other
# 		reduce by lowest, add value to count
# 19685 too high

lines = linesToList('10')
tot = 0
tot2 = 0
for line in lines:
	machine = Machine(line)
	machine.pressButtons()
	tot += machine.minToGoal()
	print(machine.solveJoltage())
	tot2 += machine.solveJoltage()
print(tot)
print(tot2)
	
