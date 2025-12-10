from readInput import linesToList
from heapq import heappush, heappop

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
		self.joltageGoal = tuple([int(j) for j in joltage])
		self.joltage = [0] * len(self.joltageGoal)
		buttons = vals[1:-1]
		self.buttons = []
		for button in buttons:
			vals = button[1:-1].split(",")
			vals = [int(v) for v in vals]
			self.buttons.append(tuple(vals))
		buttonMap = {}
		for button in self.buttons:
			for v in button:
				if v in buttonMap:
					buttonMap[v] += 1
				else:
					buttonMap[v] = 1
		self.buttonQueue = []
		for button in buttonMap:
			heappush(self.buttonQueue, (buttonMap[button], button))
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

	def pressButtonsJoltage(self):
		joltagesToCheck = []
		heappush(joltagesToCheck, (self.distToGoal(self.joltage, 0), self.joltage))
		while joltagesToCheck:
			_, self.joltage = heappop(joltagesToCheck)
			presses = self.visited_states_joltage[tuple(self.joltage)]
			print(self.joltage, self.joltageGoal)
			print(self.distToGoal(self.joltage, presses))
			# if self.distToGoal(self.joltage, presses) < 3:
			# 	input()

			for button in self.buttons:
				joltage = self.pressButtonJoltage(button)
				if tuple(joltage) in self.visited_states_joltage or not self.validJoltage(joltage):
					continue

				self.visited_states_joltage[tuple(joltage)] = presses + 1
				if tuple(joltage) == self.joltageGoal:
					return

				heappush(joltagesToCheck, (self.distToGoal(joltage, presses), joltage))

	def pressButtonJoltage(self, button):
		joltage = self.joltage[:]
		for b in button:
			joltage[b] += 1
		return joltage

	def validJoltage(self, state):
		for i, j in zip(state, self.joltageGoal):
			if i > j:
				return False
		return True

	def minToJoltage(self):
		if self.joltageGoal not in self.visited_states_joltage:
			return None
		return self.visited_states_joltage[self.joltageGoal]

	def pressButtonsJoltage2(self):
		joltagesToCheck = []
		heappush(joltagesToCheck, (self.visited_states_joltage[tuple(self.joltage)], self.joltage))
		while joltagesToCheck and self.buttonQueue:
			print(len(joltagesToCheck))
			newStates = []
			_, minButton = heappop(self.buttonQueue)
			buttons = []
			for button in self.buttons:
				if minButton in button:
					buttons.append(button)
			print(minButton, buttons, self.joltageGoal)
			while joltagesToCheck:
				presses, self.joltage = heappop(joltagesToCheck)
				states = self.generateStates(buttons, minButton)
				newStates.extend(states)

			joltagesToCheck = []
			for i in range(30):
				if not newStates:
					break
				heappush(joltagesToCheck, heappop(newStates))

	def generateStates(self, buttons, pos):
		states = {}
		states[tuple(self.joltage)] = self.visited_states_joltage[tuple(self.joltage)]
		statesToCheck = [self.joltage]
		while statesToCheck:
			state = statesToCheck.pop(0)
			presses = states[tuple(state)]
			for button in buttons:
				newState = self.pressBJState(button, state)
				if tuple(newState) in states or not self.validJoltage(newState):
					continue
				states[tuple(newState)] = presses + 1
				statesToCheck.append(newState)
		finished_states = []
		for state in states:
			if state[pos] == self.joltageGoal[pos]:
				self.visited_states_joltage[state] = states[state]
				heappush(finished_states, (states[state], list(state)))
		return finished_states

	def pressBJState(self, button, state):
		joltage = state[:]
		for b in button:
			joltage[b] += 1
		return joltage

	def distToGoal(self, joltage, presses):
		tot = 0
		for i, j in zip(joltage, self.joltageGoal):
			tot += j-i
		return tot / len(joltage)

lines = linesToList('10')
tot = 0
tot2 = 0
for line in lines:
	machine = Machine(line)
	machine.pressButtons()
	tot += machine.minToGoal()
	machine.pressButtonsJoltage()
	tot2 += machine.minToJoltage()
print(tot)
print(tot2)
	
