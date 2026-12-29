"""Assignment, shallow copy and deep copy."""

import copy

original = [[1, 2], [3, 4]]
alias = original
shallow = original[:]
deep = copy.deepcopy(original)

original[0][0] = 99
original.append([5, 6])

print("alias:  ", alias)
print("shallow:", shallow)  # shares the inner lists
print("deep:   ", deep)  # fully separate
